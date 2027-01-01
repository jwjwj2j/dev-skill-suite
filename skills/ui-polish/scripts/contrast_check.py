#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""contrast_check.py — WCAG 2.x 对比度计算（支持 rgba / alpha 合成 / CSS 变量解析 / APCA Lc 参考）。

用法：
    python scripts/contrast_check.py "#e6e8ee" "#0f1115"
    python scripts/contrast_check.py "rgba(230,232,238,0.85)" "rgba(15,17,21,0.5)" --under "#2a3548" --apca
    python scripts/contrast_check.py --pair 正文 "#e6e8ee" "#0f1115" --pair 边框 "rgba(255,255,255,0.18)" "#161a22" --ui 边框
    python scripts/contrast_check.py --from-css style.css --pair 正文 "--text-primary" "--bg-surface" --pair 辅助 "--text-muted" "--bg-surface"
    python scripts/contrast_check.py --palette palette.json

判据：正文/小字 >= 4.5:1（WCAG AA），大字(>=24px 或 19px bold)/非文本 UI 边界/图标 >= 3:1。
退出码：0 全部达标，1 存在不达标，2 参数错误。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RGBA = tuple[float, float, float, float]
RGB = tuple[float, float, float]

RGB_FUNC_RE = re.compile(r"^rgba?\(\s*([^)]+)\s*\)$", re.IGNORECASE)
CSS_VAR_DECL_RE = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;{}]+);")
CSS_VAR_USE_RE = re.compile(r"^var\(\s*(--[a-zA-Z0-9_-]+)(?:\s*,\s*([^)]+))?\s*\)$")


def load_css_vars(css_paths: list[str]) -> dict[str, str]:
    """从 CSS 文件提取自定义属性（后声明覆盖前声明）。"""
    tokens: dict[str, str] = {}
    for p in css_paths:
        text = Path(p).read_text(encoding="utf-8", errors="replace")
        # 去除 /* ... */ 注释
        text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
        for name, val in CSS_VAR_DECL_RE.findall(text):
            tokens[name.strip()] = val.strip()
    return tokens


def resolve_token(value: str, tokens: dict[str, str], depth: int = 0) -> str:
    """支持直接传 '--bg-surface' 或 'var(--bg-surface)' 递归解析为真实色值。"""
    if depth > 8:
        raise ValueError(f"CSS 变量存在循环引用：{value}")
    raw = value.strip()
    m = CSS_VAR_USE_RE.match(raw)
    if m:
        var_name, fallback = m.group(1), m.group(2)
        if var_name in tokens:
            return resolve_token(tokens[var_name], tokens, depth + 1)
        if fallback:
            return resolve_token(fallback, tokens, depth + 1)
        raise ValueError(f"未在 CSS 中找到变量：{var_name}")
    if raw.startswith("--"):
        if raw not in tokens:
            raise ValueError(f"未在 CSS 中找到变量：{raw}")
        return resolve_token(tokens[raw], tokens, depth + 1)
    return raw


def _parse_channel(tok: str) -> float:
    tok = tok.strip()
    val = float(tok[:-1]) / 100.0 if tok.endswith("%") else float(tok) / 255.0
    if not (0.0 <= val <= 1.0):
        raise ValueError(f"RGB 通道越界：{tok}")
    return val


def _parse_alpha(tok: str) -> float:
    tok = tok.strip()
    val = float(tok[:-1]) / 100.0 if tok.endswith("%") else float(tok)
    if not (0.0 <= val <= 1.0):
        raise ValueError(f"Alpha 通道越界：{tok}")
    return val


def parse_color(value: str) -> RGBA:
    """支持 #rgb / #rgba / #rrggbb / #rrggbbaa / rgb(...) / rgba(...)。"""
    raw = value.strip()
    m = RGB_FUNC_RE.match(raw)
    if m:
        inner = m.group(1).strip()
        if "," in inner:
            parts = [p.strip() for p in inner.split(",")]
            if len(parts) not in (3, 4):
                raise ValueError(f"无法解析颜色：{value}")
            r, g, b = (_parse_channel(p) for p in parts[:3])
            a = _parse_alpha(parts[3]) if len(parts) == 4 else 1.0
            return (r, g, b, a)
        if "/" in inner:
            left, right = inner.split("/", 1)
            rgb_parts = left.split()
            if len(rgb_parts) != 3:
                raise ValueError(f"无法解析颜色：{value}")
            r, g, b = (_parse_channel(p) for p in rgb_parts)
            return (r, g, b, _parse_alpha(right))
        rgb_parts = inner.split()
        if len(rgb_parts) == 3:
            r, g, b = (_parse_channel(p) for p in rgb_parts)
            return (r, g, b, 1.0)
        raise ValueError(f"无法解析颜色：{value}")

    v = raw.lstrip("#")
    if re.fullmatch(r"[0-9a-fA-F]{3}", v):
        v = "".join(c * 2 for c in v) + "ff"
    elif re.fullmatch(r"[0-9a-fA-F]{4}", v):
        v = "".join(c * 2 for c in v)
    elif re.fullmatch(r"[0-9a-fA-F]{6}", v):
        v = v + "ff"
    elif not re.fullmatch(r"[0-9a-fA-F]{8}", v):
        raise ValueError(f"无法解析颜色：{value}（支持 #rgb/#rgba/#rrggbb/#rrggbbaa/rgb()/rgba()）")
    return tuple(int(v[i : i + 2], 16) / 255.0 for i in (0, 2, 4, 6))  # type: ignore[return-value]


def composite_over(fg: RGBA, bg: RGB) -> RGB:
    fr, fg_c, fb, fa = fg
    br, bg_c, bb = bg
    return (
        fr * fa + br * (1.0 - fa),
        fg_c * fa + bg_c * (1.0 - fa),
        fb * fa + bb * (1.0 - fa),
    )


def rgb_to_hex(rgb: RGB) -> str:
    return "#{:02x}{:02x}{:02x}".format(*(max(0, min(255, round(c * 255))) for c in rgb))


def resolve_pair(
    fg_str: str,
    bg_str: str,
    under_str: str | None = None,
    tokens: dict[str, str] | None = None,
) -> tuple[RGB, RGB, bool, str, str]:
    tok = tokens or {}
    fg_resolved = resolve_token(fg_str, tok)
    bg_resolved = resolve_token(bg_str, tok)
    under_resolved = resolve_token(under_str, tok) if under_str else None

    fg = parse_color(fg_resolved)
    bg = parse_color(bg_resolved)
    composited = False

    if bg[3] < 1.0:
        if not under_resolved:
            raise ValueError(
                f"背景 {bg_resolved} 含透明度，无法直接算对比度；请通过 --under 或 JSON 的 under 指定底层不透明底色"
            )
        under = parse_color(under_resolved)
        if under[3] < 1.0:
            raise ValueError(f"底层底色 under ({under_resolved}) 必须为不透明颜色")
        eff_bg = composite_over(bg, under[:3])
        composited = True
    else:
        eff_bg = bg[:3]

    if fg[3] < 1.0:
        eff_fg = composite_over(fg, eff_bg)
        composited = True
    else:
        eff_fg = fg[:3]

    return eff_fg, eff_bg, composited, fg_resolved, bg_resolved


def luminance(rgb: RGB) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_rgb(fg: RGB, bg: RGB) -> float:
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def apca_lc(fg: RGB, bg: RGB) -> float:
    def y_apca(rgb: RGB) -> float:
        y = 0.2126729 * (rgb[0] ** 2.4) + 0.7151522 * (rgb[1] ** 2.4) + 0.0721750 * (rgb[2] ** 2.4)
        return y if y >= 0.022 else y + (0.022 - y) ** 1.414

    txt_y, bg_y = y_apca(fg), y_apca(bg)
    if abs(bg_y - txt_y) < 0.0005:
        return 0.0
    if bg_y > txt_y:
        sapc = (bg_y ** 0.56 - txt_y ** 0.57) * 1.14
        return 0.0 if sapc < 0.1 else (sapc - 0.027) * 100.0
    sapc = (bg_y ** 0.65 - txt_y ** 0.62) * 1.14
    return 0.0 if sapc > -0.1 else (sapc + 0.027) * 100.0


def main() -> int:
    parser = argparse.ArgumentParser(description="WCAG 2.x 对比度检查（支持 rgba/alpha 合成、CSS 变量与 APCA 参考）")
    parser.add_argument("colors", nargs="*", help="fg bg 两个颜色（或 CSS 变量名）")
    parser.add_argument("--from-css", action="append", default=[], metavar="CSS", help="从 CSS 文件解析自定义变量")
    parser.add_argument("--under", help="当 bg 含透明度时，指定其下方的不透明底色")
    parser.add_argument("--pair", nargs=3, action="append", metavar=("NAME", "FG", "BG"), default=[])
    parser.add_argument("--large", action="append", default=[], metavar="NAME", help="按大字标准(3:1)判定的 pair 名")
    parser.add_argument("--ui", action="append", default=[], metavar="NAME", help="按非文本 UI 边界/图标标准(3:1)判定的 pair 名")
    parser.add_argument("--palette", help="JSON 文件：[{name,fg,bg,under?,large?,ui?}]")
    parser.add_argument("--apca", action="store_true", help="附加输出 APCA Lc 感知对比度参考值")
    known_flags = {"--from-css", "--under", "--pair", "--large", "--ui", "--palette", "--apca", "--help", "-h"}
    raw_argv = sys.argv[1:]
    if any(a == "--from-css" or a.startswith("--from-css=") for a in raw_argv):
        normalized_argv = [
            f"var({a})" if (a.startswith("--") and a.split("=", 1)[0] not in known_flags) else a
            for a in raw_argv
        ]
    else:
        normalized_argv = raw_argv
    args = parser.parse_args(normalized_argv)

    try:
        tokens = load_css_vars(args.from_css) if args.from_css else {}
    except OSError as exc:
        print(f"读取 CSS 失败：{exc}", file=sys.stderr)
        return 2

    pairs: list[dict] = []
    if args.palette:
        pairs.extend(json.loads(Path(args.palette).read_text(encoding="utf-8")))
    for name, fg, bg in args.pair:
        pairs.append({
            "name": name,
            "fg": fg,
            "bg": bg,
            "under": args.under,
            "large": name in args.large,
            "ui": name in args.ui,
        })
    if len(args.colors) == 2:
        pairs.append({
            "name": "默认",
            "fg": args.colors[0],
            "bg": args.colors[1],
            "under": args.under,
            "large": False,
            "ui": False,
        })
    elif len(args.colors) != 0:
        print("参数错误：位置参数需提供 fg bg 两个颜色。", file=sys.stderr)
        return 2
    if not pairs:
        parser.print_help()
        return 2

    failed = 0
    for p in pairs:
        try:
            eff_fg, eff_bg, composited, fg_res, bg_res = resolve_pair(
                p["fg"], p["bg"], p.get("under") or args.under, tokens
            )
            ratio = contrast_rgb(eff_fg, eff_bg)
        except ValueError as exc:
            print(f"ERROR {p.get('name', '?')}: {exc}")
            failed += 1
            continue
        relaxed = bool(p.get("large") or p.get("ui"))
        threshold = 3.0 if relaxed else 4.5
        ok = ratio >= threshold
        failed += 0 if ok else 1
        if p.get("ui") and not p.get("large"):
            grade = "AA-UI" if ok else "FAIL"
        else:
            grade = "AAA" if ratio >= (4.5 if relaxed else 7.0) else ("AA" if ok else "FAIL")
        disp_fg = f"{p['fg']}({fg_res})" if fg_res != p["fg"] else p["fg"]
        disp_bg = f"{p['bg']}({bg_res})" if bg_res != p["bg"] else p["bg"]
        eff_note = f" [合成→{rgb_to_hex(eff_fg)} on {rgb_to_hex(eff_bg)}]" if composited else ""
        apca_note = f", APCA Lc={apca_lc(eff_fg, eff_bg):+.1f}" if args.apca else ""
        print(
            f"{'PASS' if ok else 'FAIL'} {p.get('name', '?')}: {disp_fg} on {disp_bg}{eff_note} = {ratio:.2f}:1 "
            f"(需 >= {threshold:.1f}, {grade}{apca_note})"
        )

    print(f"\n{len(pairs) - failed}/{len(pairs)} 达标")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
