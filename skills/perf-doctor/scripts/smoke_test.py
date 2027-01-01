#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""smoke_test.py — perf-doctor 技能结构与引用自检。"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED = [
    "SKILL.md",
    "agents/openai.yaml",
    "agents/doubao.yaml",
    "references/protocol.md",
    "references/perf-template.md",
    "references/anti-patterns.md",
    "references/gotchas.md",
    "scripts/bench_compare.py",
    "scripts/smoke_test.py",
]

TRIGGER_WORDS = ["太卡", "掉帧", "加载慢", "响应慢", "内存泄漏", "优化性能"]
EXCLUDE_WORDS = ["ui-polish", "bug-hunter", "code-craft", "jiu-jiu-wei-gong"]
DISPLAY_NAME = "量化性能优化"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skill", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args()
    root = Path(args.skill).resolve()
    results: list[tuple[bool, str]] = []

    def check(ok: bool, msg: str) -> None:
        results.append((ok, msg))

    for rel in REQUIRED:
        check((root / rel).is_file(), f"存在 {rel}")

    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    lines = skill.splitlines()
    end = next((i for i, line in enumerate(lines[1:], 1) if line.strip() == "---"), None)
    check(bool(lines) and lines[0].strip() == "---" and end is not None, "frontmatter 闭合")
    fm = "\n".join(lines[: end or 1])
    check("name: perf-doctor" in fm, "frontmatter name")
    check(f'display_name: "{DISPLAY_NAME}"' in fm, "frontmatter display_name")
    check(len(lines) <= 100, f"SKILL.md 总行数 <= 100（当前 {len(lines)}）")

    for w in TRIGGER_WORDS:
        check(w in fm, f"description 含触发词「{w}」")
    for w in EXCLUDE_WORDS:
        check(w in fm, f"description 含排除词「{w}」")

    for rel in ("agents/doubao.yaml", "agents/openai.yaml"):
        t = (root / rel).read_text(encoding="utf-8")
        check(f'display_name: "{DISPLAY_NAME}"' in t, f"{rel} display_name 一致")

    for m in re.findall(r"`([^`]+)`", skill):
        v = m.strip().split("#", 1)[0]
        if v.startswith(("references/", "scripts/")) and " " not in v:
            check((root / v).exists(), f"引用可达 {v}")

    anti_count = len(re.findall(r"^## \d+\s", (root / "references/anti-patterns.md").read_text(encoding="utf-8"), flags=re.M))
    check(anti_count >= 6, f"anti-patterns.md >= 6（当前 {anti_count}）")

    got_count = len(re.findall(r"^## \d+\s", (root / "references/gotchas.md").read_text(encoding="utf-8"), flags=re.M))
    check(got_count >= 1, f"gotchas.md 真实坑 >= 1（当前 {got_count}）")

    for script in root.joinpath("scripts").glob("*.py"):
        try:
            compile(script.read_text(encoding="utf-8"), str(script), "exec")
            check(True, f"scripts/{script.name} 语法可编译")
        except SyntaxError as exc:
            check(False, f"scripts/{script.name} 语法错误：{exc}")

    passed = sum(1 for ok, _ in results if ok)
    failed = len(results) - passed
    print(f"[{root}]")
    for ok, msg in results:
        print(("PASS " if ok else "FAIL ") + msg)
    print(f"\n{passed}/{len(results)} 通过，{failed} 失败")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
