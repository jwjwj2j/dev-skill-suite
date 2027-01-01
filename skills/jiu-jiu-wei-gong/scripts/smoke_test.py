#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""smoke_test.py — jiu-jiu-wei-gong (v2.5) 技能结构与引用自检。"""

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
    "references/ten-questions.md",
    "references/anti-patterns.md",
    "references/gotchas.md",
    "references/report-template.md",
    "scripts/audit_scope.py",
    "scripts/run_gates.py",
    "scripts/smoke_test.py",
    "scripts/session_start.py",
    "scripts/install_global_shell.py",
]

TRIGGER_WORDS = ["检查有没有漏", "写少了", "自审", "别糊弄", "完成", "收尾"]
EXCLUDE_WORDS = ["纯问答", "纯检索", "方案/架构评审", "code-review", "快档"]
DISPLAY_NAME = "久久为功"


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

    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        print("FATAL: SKILL.md 不存在")
        return 1
    skill = skill_path.read_text(encoding="utf-8")
    lines = skill.splitlines()

    end = next((i for i, line in enumerate(lines[1:], 1) if line.strip() == "---"), None)
    check(bool(lines) and lines[0].strip() == "---" and end is not None, "frontmatter 闭合")
    fm = "\n".join(lines[: end or 1])
    check("name: jiu-jiu-wei-gong" in fm, "frontmatter name")
    check(f'display_name: "{DISPLAY_NAME}"' in fm, "frontmatter display_name")
    check("description:" in fm, "frontmatter description")
    check(len(lines) <= 100, f"SKILL.md 总行数 <= 100（当前 {len(lines)}）")

    for token in ["TODO", "FILL:", "{{"]:
        check(token not in skill, f"SKILL.md 无占位符 {token}")
    for word in TRIGGER_WORDS:
        check(word in fm, f"description 含触发词「{word}」")
    for word in EXCLUDE_WORDS:
        check(word in fm, f"description 含排除词「{word}」")

    for rel in ("agents/doubao.yaml", "agents/openai.yaml"):
        p = root / rel
        if p.is_file():
            text = p.read_text(encoding="utf-8")
            check(f'display_name: "{DISPLAY_NAME}"' in text, f"{rel} display_name 一致")
            check("interface:" in text, f"{rel} 使用 interface 嵌套")

    referenced = set()
    for text in (skill, (root / "references/protocol.md").read_text(encoding="utf-8")):
        for match in re.findall(r"`([^`]+)`", text):
            value = match.strip().replace("<本技能目录>/", "").split("#", 1)[0]
            if value.startswith(("references/", "scripts/")) and " " not in value:
                referenced.add(value)
    for rel in sorted(referenced):
        check((root / rel).exists(), f"引用可达 {rel}")

    protocol = (root / "references/protocol.md").read_text(encoding="utf-8")
    for heading in ["## 目录", "## 第零步", "## 一、", "## 二、", "## 三、", "## 四、", "## 五、", "## 六、", "## 借口表"]:
        check(heading in protocol, f"protocol.md 含 {heading}")

    ten = (root / "references/ten-questions.md").read_text(encoding="utf-8")
    ten_count = len(re.findall(r"^### \d+\s", ten, flags=re.M))
    check(ten_count == 10, f"ten-questions.md 十问齐全（当前 {ten_count}）")

    anti = (root / "references/anti-patterns.md").read_text(encoding="utf-8")
    anti_count = len(re.findall(r"^## \d+\s", anti, flags=re.M))
    check(anti_count >= 12, f"anti-patterns.md 至少 12 个反例（当前 {anti_count}）")

    got = (root / "references/gotchas.md").read_text(encoding="utf-8")
    got_count = len(re.findall(r"^## \d+\s", got, flags=re.M))
    check(got_count >= 4, f"gotchas.md 真实坑 >= 4（当前 {got_count}）")

    report = (root / "references/report-template.md").read_text(encoding="utf-8")
    for token in ["基准：", "最坏一处", "已修", "门禁实测", "未审", "附录"]:
        check(token in report, f"report-template.md 含「{token}」")

    try:
        sys.path.insert(0, str(root / "scripts"))
        from install_global_shell import shell_text

        shell_lines = len(shell_text(root).splitlines())
        check(shell_lines <= 60, f"全局薄壳 <= 60 行（当前 {shell_lines}）")
    except Exception as exc:
        check(False, f"全局薄壳生成失败：{exc}")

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
