#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""visual_capture.py — 基于 Python Playwright + 本机 Chrome/Edge 的真实多视口视觉采集、溢出检测与 100% 局部裁切工具。

用法：
    python scripts/visual_capture.py --file path/to/index.html --out ./evidence --crops
    python scripts/visual_capture.py --file path/to/index.html --click '[data-range="7d"]' --out ./evidence
    python scripts/visual_capture.py --stitch ./a/desktop-1440x900.png ./b/desktop-1440x900.png --out ./ab-compare.png

退出码：0 采集成功且无溢出/运行时报错；1 采集成功但发现横向溢出或运行时报错；2 环境缺失或参数错误。
"""

from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import re
import socketserver
import sys
import threading
import urllib.parse
from pathlib import Path

VIEWPORTS = [
    ("desktop-1440x900", 1440, 900),
    ("tablet-768x1024", 768, 1024),
    ("mobile-375x812", 375, 812),
]

BROWSER_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path.split("?", 1)[0] == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        super().do_GET()

    def log_message(self, format: str, *args) -> None:  # noqa: A002
        return


def start_static_server(root_dir: Path) -> tuple[socketserver.TCPServer, int]:
    handler = functools.partial(_QuietHandler, directory=str(root_dir))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port


def find_system_browser() -> str | None:
    for cand in BROWSER_CANDIDATES:
        if cand and os.path.isfile(cand):
            return cand
    return None


def stitch_side_by_side(left_path: Path, right_path: Path, out_path: Path, left_label: str, right_label: str) -> int:
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("拼接对比图需要 Pillow（PIL），当前环境未安装。", file=sys.stderr)
        return 2

    img_l = Image.open(left_path).convert("RGB")
    img_r = Image.open(right_path).convert("RGB")
    target_h = min(img_l.height, img_r.height)
    if img_l.height != target_h:
        img_l = img_l.resize((round(img_l.width * target_h / img_l.height), target_h), Image.Resampling.LANCZOS)
    if img_r.height != target_h:
        img_r = img_r.resize((round(img_r.width * target_h / img_r.height), target_h), Image.Resampling.LANCZOS)

    header_h, gap = 36, 4
    canvas = Image.new("RGB", (img_l.width + img_r.width + gap, target_h + header_h), (24, 27, 34))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, img_l.width - 1, header_h - 1], fill=(32, 36, 46))
    draw.rectangle([img_l.width + gap, 0, canvas.width - 1, header_h - 1], fill=(24, 42, 68))
    draw.text((12, 10), left_label, fill=(230, 234, 242))
    draw.text((img_l.width + gap + 12, 10), right_label, fill=(140, 190, 255))
    canvas.paste(img_l, (0, header_h))
    canvas.paste(img_r, (img_l.width + gap, header_h))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)
    print(f"已生成并排对比图：{out_path} ({canvas.width}x{canvas.height})")
    return 0


def _launch_browser(pw, executable_path: str | None) -> tuple[object, str]:
    sys_browser = executable_path or find_system_browser()
    kwargs: dict = {"headless": True, "args": ["--disable-dev-shm-usage", "--no-sandbox"]}
    if sys_browser:
        kwargs["executable_path"] = sys_browser
    return pw.chromium.launch(**kwargs), (sys_browser or "playwright-chromium")


def _capture_crops(page, out_dir: Path, width: int, height: int, saved: list[str]) -> None:
    cw, ch = 480, 270
    regions = [
        ("crop-top-left", 0, 0),
        ("crop-top-right", width - cw, 0),
        ("crop-bottom-left", 0, height - ch),
        ("crop-bottom-right", width - cw, height - ch),
        ("crop-center", (width - cw) // 2, (height - ch) // 2),
    ]
    for rname, rx, ry in regions:
        cpath = out_dir / f"{rname}.png"
        page.screenshot(path=str(cpath), clip={"x": rx, "y": ry, "width": cw, "height": ch})
        saved.append(str(cpath))


def _run_clicks(page, selectors: list[str], out_dir: Path, wait_ms: int, full_page: bool, saved: list[str]) -> bool:
    overflowed = False
    for idx, raw_sel in enumerate(selectors, 1):
        selector = re.sub(r'(\[[a-zA-Z0-9_-]+=)([^\'"\]\s]+)(\])', r'\1"\2"\3', raw_sel)
        page.locator(selector).first.click(timeout=5000)
        if wait_ms > 0:
            page.wait_for_timeout(wait_ms)
        click_png = out_dir / f"interact-{idx}.png"
        page.screenshot(path=str(click_png), full_page=full_page)
        saved.append(str(click_png))
        if page.evaluate("() => document.documentElement.scrollWidth > window.innerWidth + 1"):
            overflowed = True
    return overflowed


def _capture_viewport(browser, target_url: str, vp_name: str, width: int, height: int, args, out_dir: Path, saved: list[str]) -> dict:
    context = browser.new_context(viewport={"width": width, "height": height}, device_scale_factor=1)
    page = context.new_page()
    console_errors: list[str] = []
    page_errors: list[str] = []
    page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
    page.on("pageerror", lambda err: page_errors.append(str(err)))

    page.goto(target_url, wait_until="networkidle", timeout=20000)
    if args.wait > 0:
        page.wait_for_timeout(args.wait)

    metrics = page.evaluate(
        """() => ({
            innerWidth: window.innerWidth,
            scrollWidth: document.documentElement.scrollWidth,
            scrollHeight: document.documentElement.scrollHeight,
            overflowX: document.documentElement.scrollWidth > window.innerWidth + 1
        })"""
    )

    full_png = out_dir / f"{vp_name}.png"
    page.screenshot(path=str(full_png), full_page=args.full_page)
    saved.append(str(full_png))

    if vp_name == "desktop-1440x900":
        if args.crops:
            _capture_crops(page, out_dir, width, height, saved)
        if args.click and _run_clicks(page, args.click, out_dir, args.wait, args.full_page, saved):
            metrics["overflowX"] = True

    context.close()
    ok = not bool(metrics["overflowX"] or console_errors or page_errors)
    return {
        "name": vp_name, "width": width, "height": height, **metrics,
        "console_errors": console_errors, "page_errors": page_errors, "ok": ok,
    }


def capture(args: argparse.Namespace) -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(
            "[视觉采集降级] 当前 Python 环境未安装 playwright。\n"
            "请在 ui-polish-report.md 中明写「前后对比：未采集（缺运行环境）→ 待实机视觉验收」。",
            file=sys.stderr,
        )
        return 2

    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    httpd = None
    target_url = args.url

    if args.file:
        abs_file = Path(args.file).resolve()
        if not abs_file.is_file():
            print(f"文件不存在：{abs_file}", file=sys.stderr)
            return 2
        httpd, port = start_static_server(abs_file.parent)
        target_url = f"http://127.0.0.1:{port}/{urllib.parse.quote(abs_file.name)}"

    report: dict = {"url": target_url, "browser": "", "viewports": [], "saved": []}
    try:
        with sync_playwright() as p:
            browser, browser_name = _launch_browser(p, args.executable_path)
            report["browser"] = browser_name
            for vp_name, width, height in VIEWPORTS:
                vp_res = _capture_viewport(browser, target_url, vp_name, width, height, args, out_dir, report["saved"])
                report["viewports"].append(vp_res)
            browser.close()
    finally:
        if httpd:
            httpd.shutdown()

    (out_dir / "capture-meta.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    has_issues = any(not vp["ok"] for vp in report["viewports"])

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"[视觉采集完成] 浏览器：{report['browser']} | 产出 {len(report['saved'])} 张图 → {out_dir}")
        for vp in report["viewports"]:
            tag = "PASS" if vp["ok"] else "FAIL"
            print(
                f"  [{tag}] {vp['name']}: scrollWidth={vp['scrollWidth']}/{vp['innerWidth']} "
                f"overflowX={vp['overflowX']} consoleErr={len(vp['console_errors'])} pageErr={len(vp['page_errors'])}"
            )
    return 1 if has_issues else 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Python Playwright 多视口视觉采集、溢出检测与 100% 裁切工具")
    parser.add_argument("--url", help="目标 URL")
    parser.add_argument("--file", help="本地 HTML 文件（自动起 127.0.0.1 临时静态服务）")
    parser.add_argument("--out", help="输出目录（--stitch 模式下为输出 PNG 路径）")
    parser.add_argument("--crops", action="store_true", help="导出 1440x900 四角+中心共 5 张 480x270 原始裁切")
    parser.add_argument("--click", action="append", default=[], metavar="SELECTOR", help="在 1440x900 视口依次点击选择器并拍交互态图")
    parser.add_argument("--full-page", action="store_true", help="整页长截图（默认首屏视口）")
    parser.add_argument("--wait", type=int, default=400, help="加载后等待毫秒数（默认 400）")
    parser.add_argument("--executable-path", help="显式指定 Chrome/Edge 路径")
    parser.add_argument("--stitch", nargs=2, metavar=("LEFT_PNG", "RIGHT_PNG"), help="将两张图左右并排拼接对比")
    parser.add_argument("--labels", nargs=2, default=["Before / A", "After / B"], metavar=("L", "R"), help="并排对比标题")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if args.stitch:
        if not args.out:
            print("参数错误：--stitch 需要指定 --out <对比图.png>。", file=sys.stderr)
            return 2
        return stitch_side_by_side(Path(args.stitch[0]), Path(args.stitch[1]), Path(args.out), args.labels[0], args.labels[1])

    if (not args.url and not args.file) or not args.out:
        parser.print_help()
        return 2
    return capture(args)


if __name__ == "__main__":
    sys.exit(main())
