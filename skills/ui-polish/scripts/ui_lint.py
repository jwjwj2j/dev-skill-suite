#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ui_lint.py — 静态扫描 CSS/HTML/JS 中的常见视觉廉价味与美学违例。

用法：
    python scripts/ui_lint.py path/to/style.css path/to/index.html
    python scripts/ui_lint.py src/ui --json
    python scripts/ui_lint.py src/ --strict   # 将 WARNING 也计为失败退出码

检查项（确定性规则，堵死低级廉价味）：
  1. raw-black-bg         深色底用纯黑 #000/#000000（缺带色相深灰阶）
  2. single-heavy-shadow  单层重黑阴影（alpha >= 0.18）而非双层复合软影
  3. off-grid-spacing     padding/margin/gap 出现明显离 4pt 网格的随手值（如 5/7/13/17/27px）
  4. layout-transition    使用 transition: all 或过渡 width/height/top/left/margin 触发重排
  5. ai-slop-gradient     高频 AI 模板紫蓝彩虹渐变（#6366f1 + #a855f7/#8b5cf6）
  6. decorative-infinite  常驻无限 bounce/pulse/float 装饰动画
  7. hard-radial-stop     Canvas createRadialGradient 末端 addColorStop(1, ...) 透明度非 0
  8. missing-a11y-motion  含动画/交互但未见 prefers-reduced-motion 或 :focus-visible（覆盖 .css 与 .html <style>）
  9. rm-transition-none   prefers-reduced-motion 中写 transition: none（会丢失 transitionend 卡死弹层卸载，应改 0.01ms !important）
 10. outline-none-focus   :focus/:focus-visible 直接写 outline: none/0 且同行无可见替代（box-shadow/border）
 11. magic-z-index        出现 >=5 位魔法 z-index（如 99999），请归一到语义叠层阶梯（100–800 / <=9999）

退出码：0 无 ERROR（strict 模式下无 WARNING）；1 有违规；2 参数/路径错误。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EXTS = {".css", ".scss", ".less", ".html", ".htm", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte"}
CSS_LIKE_EXTS = {".css", ".scss", ".less", ".html", ".htm", ".vue", ".svelte"}
PURE_CSS_EXTS = {".css", ".scss", ".less"}
SKIP_DIRS = {"node_modules", "dist", ".git", "build"}

RAW_BLACK_BG_RE = re.compile(r"background(?:-color)?\s*:\s*(?:#000000|#000\b|rgb\(\s*0\s*,\s*0\s*,\s*0\s*\))", re.I)
BOX_SHADOW_RE = re.compile(r"box-shadow\s*:\s*([^;{}]+);", re.I)
HEAVY_BLACK_ALPHA_RE = re.compile(r"rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*0?\.([2-9]\d*|1[89])\s*\)")
SPACING_PROP_RE = re.compile(r"\b(?:padding|margin|gap|row-gap|column-gap)(?:-(?:top|right|bottom|left))?\s*:\s*([^;{}]+);", re.I)
PX_VAL_RE = re.compile(r"(?<![.\d-])(\d+)px\b")
TRANSITION_ALL_RE = re.compile(r"transition(?:-property)?\s*:[^;{}]*\b(all|width|height|top|left|right|bottom|margin|padding)\b", re.I)
AI_SLOP_GRADIENT_RE = re.compile(r"linear-gradient\([^;{}]*(?:#6366f1|#4f46e5)[^;{}]*(?:#a855f7|#8b5cf6|#ec4899)", re.I)
INFINITE_DECOR_RE = re.compile(r"animation[^;{}]*\b(?:bounce|pulse|float|wobble|shake)\w*[^;{}]*\binfinite\b", re.I)
HARD_RADIAL_STOP_RE = re.compile(
    r"addColorStop\(\s*1(?:\.0)?\s*,\s*['\"]rgba\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*,\s*(0?\.[1-9]\d*|1(?:\.0)?)\s*\)['\"]",
    re.I,
)
OUTLINE_NONE_FOCUS_RE = re.compile(r":focus(?:-visible)?[^{;\n]*\{[^}]*\boutline\s*:\s*(?:none|0)\b", re.I)
MAGIC_ZINDEX_RE = re.compile(r"\bz-index\s*:\s*([1-9]\d{4,})\b", re.I)
RM_BLOCK_RE = re.compile(r"@media\s*\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)\s*\{", re.I)
ALLOWED_SMALL_PX = {0, 1, 2, 3, 6, 10, 14}


def iter_files(targets: list[str]) -> list[Path]:
    found: list[Path] = []
    for raw in targets:
        p = Path(raw)
        if not p.exists():
            continue
        if p.is_file():
            found.append(p)
        else:
            for item in sorted(p.rglob("*")):
                if item.is_file() and item.suffix.lower() in EXTS and not any(d in SKIP_DIRS for d in item.parts):
                    found.append(item)
    return found


def strip_css_comments(text: str) -> str:
    return re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)


def count_top_level_commas(expr: str) -> int:
    depth = 0
    commas = 0
    for ch in expr:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == "," and depth == 0:
            commas += 1
    return commas


def _lint_css_line(file_str: str, lineno: int, line: str, findings: list[dict]) -> None:
    def add(severity: str, rule: str, detail: str) -> None:
        findings.append({"file": file_str, "line": lineno, "severity": severity, "rule": rule, "detail": detail})

    if RAW_BLACK_BG_RE.search(line):
        add("WARN", "raw-black-bg", "背景使用纯黑 #000，建议改用带冷暖色相的深灰阶（如 #0b0d12）")
    for m in BOX_SHADOW_RE.finditer(line):
        val = m.group(1)
        if count_top_level_commas(val) == 0 and "inset" not in val.lower() and HEAVY_BLACK_ALPHA_RE.search(val):
            add("WARN", "single-heavy-shadow", "单层重黑阴影易显脏，建议拆为接触近影 + 低透明大柔光双层复合阴影")
    for m in SPACING_PROP_RE.finditer(line):
        for px_m in PX_VAL_RE.finditer(m.group(1)):
            px = int(px_m.group(1))
            if px > 0 and px % 4 != 0 and px not in ALLOWED_SMALL_PX:
                add("WARN", "off-grid-spacing", f"间距 {px}px 偏离 4pt/8pt 网格，建议归一到最近网格档")
    t_m = TRANSITION_ALL_RE.search(line)
    if t_m:
        add("ERROR", "layout-transition", f"过渡包含 `{t_m.group(1)}`，易触发重排或失控；请仅过渡 transform/opacity/color")
    if AI_SLOP_GRADIENT_RE.search(line):
        add("WARN", "ai-slop-gradient", "检测到高频 AI 模板紫蓝渐变，请对照 art-direction.md 选定产品专属配色")
    if INFINITE_DECOR_RE.search(line):
        add("WARN", "decorative-infinite", "检测到常驻无限装饰动画，若无持续状态语义请改为事件触发")
    if OUTLINE_NONE_FOCUS_RE.search(line) and not re.search(r"box-shadow|border(?:-color)?\s*:", line, re.I):
        add("WARN", "outline-none-focus", "焦点态直接 outline: none/0 且缺少可见替代指示器（Tailwind v4 请用 outline-hidden 保 forced-colors）")
    zm = MAGIC_ZINDEX_RE.search(line)
    if zm:
        add("WARN", "magic-z-index", f"检测到魔法 z-index: {zm.group(1)}，建议归一到语义叠层令牌（Atlassian 100–800 / 上限 <=9999）")


def _lint_css_a11y(file_str: str, suffix: str, cleaned: str, findings: list[dict]) -> None:
    if suffix in PURE_CSS_EXTS:
        css_text = cleaned
    elif suffix in CSS_LIKE_EXTS:
        css_text = "\n".join(re.findall(r"<style[^>]*>([\s\S]*?)</style>", cleaned, flags=re.I))
    else:
        return
    if not css_text:
        return

    if re.search(r"@keyframes|\banimation\b|\btransition\b", css_text) and "prefers-reduced-motion" not in css_text:
        findings.append({
            "file": file_str, "line": 1, "severity": "WARN", "rule": "missing-reduced-motion",
            "detail": "样式含动画/过渡但未见 prefers-reduced-motion 降级处理",
        })
    # Check for dangerous `transition: none` inside prefers-reduced-motion blocks (breaks transitionend unmount)
    for m in RM_BLOCK_RE.finditer(cleaned):
        depth, pos = 1, m.end()
        while pos < len(cleaned) and depth > 0:
            if cleaned[pos] == "{":
                depth += 1
            elif cleaned[pos] == "}":
                depth -= 1
            pos += 1
        block = cleaned[m.end() : pos]
        if re.search(r"\btransition\s*:\s*none\b", block, re.I):
            lineno = cleaned[: m.start()].count("\n") + 1
            findings.append({
                "file": file_str, "line": lineno, "severity": "ERROR", "rule": "rm-transition-none",
                "detail": "prefers-reduced-motion 中写 transition: none 会丢失 transitionend 卡死弹层卸载；请改用 transition-duration: 0.01ms !important（见 gotchas.md#5）",
            })
    has_interactive = bool(
        re.search(r"(?:\b(?:button|input|a|select|textarea)\b|\.(?:btn|button|seg-btn|filter-btn|tab)\b)[^\{\n]*:hover", css_text)
    )
    if has_interactive and ":focus-visible" not in css_text and ":focus" not in css_text:
        findings.append({
            "file": file_str, "line": 1, "severity": "WARN", "rule": "missing-focus-state",
            "detail": "交互元素有 :hover 但未见 :focus-visible / :focus 键盘焦点态",
        })


def lint_file(path: Path) -> list[dict]:
    findings: list[dict] = []
    suffix = path.suffix.lower()
    raw_text = path.read_text(encoding="utf-8", errors="replace")
    is_css_like = suffix in CSS_LIKE_EXTS
    cleaned = strip_css_comments(raw_text) if is_css_like else raw_text
    file_str = str(path)

    for i, line in enumerate(cleaned.splitlines(), 1):
        if is_css_like:
            _lint_css_line(file_str, i, line, findings)
        if HARD_RADIAL_STOP_RE.search(line):
            findings.append({
                "file": file_str, "line": i, "severity": "ERROR", "rule": "hard-radial-stop",
                "detail": "径向渐变末端 stop alpha 非 0，会画出廉价硬圆边界（见 gotchas.md#1）",
            })

    _lint_css_a11y(file_str, suffix, cleaned, findings)
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="UI 视觉廉价味与基础工程规范静态扫描")
    parser.add_argument("targets", nargs="+", help="要扫描的 CSS/HTML/JS 文件或目录")
    parser.add_argument("--strict", action="store_true", help="将 WARN 也计为非零退出")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    files = iter_files(args.targets)
    if not files:
        print("未找到可扫描的样式/页面文件。", file=sys.stderr)
        return 2

    all_findings: list[dict] = []
    for f in files:
        all_findings.extend(lint_file(f))

    errors = [x for x in all_findings if x["severity"] == "ERROR"]
    warns = [x for x in all_findings if x["severity"] == "WARN"]

    if args.json:
        print(json.dumps({
            "scanned_files": len(files),
            "errors": len(errors),
            "warnings": len(warns),
            "findings": all_findings,
        }, ensure_ascii=False, indent=2))
    else:
        print(f"扫描 {len(files)} 个文件 | ERROR: {len(errors)} | WARN: {len(warns)}")
        for item in all_findings:
            print(f"[{item['severity']}] {item['file']}:{item['line']} ({item['rule']}) — {item['detail']}")
        if not all_findings:
            print("PASS 未发现静态视觉廉价味违例。")

    return 1 if (errors or (args.strict and warns)) else 0


if __name__ == "__main__":
    sys.exit(main())
