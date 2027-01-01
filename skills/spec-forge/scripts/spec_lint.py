#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""spec_lint.py — 机械校验 spec.md 的完整性与可证伪性。

用法：
    python scripts/spec_lint.py spec.md
    python scripts/spec_lint.py spec.md --strict --json

检查项：
  1. 必备 7 大节齐全（目标 / 明确不做 / 方案取舍 / 核心契约 / 边界与失败模式 / 验收标准 / 实施计划）
  2. 方案取舍含至少 1 个「否决方案」
  3. 验收标准含至少 2 条 AC 项（`- [ ]` 或 `AC1`）
  4. 无未填占位符（TODO / TBD / FIXME / 待定 / <...>）
  5. 捕获高频不可证伪模糊词（尽量快 / 适当优化 / 合理处理 / 体验流畅 / 优雅降级 / 差不多）

退出码：0 通过；1 存在 ERROR（strict 下含 WARN）；2 文件不存在或参数错误。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    ("目标", r"^##\s+.*(目标|Goal)"),
    ("明确不做", r"^##\s+.*(明确不做|Non-Goals|不做)"),
    ("方案取舍", r"^##\s+.*(方案取舍|方案对比|决策|Trade-off)"),
    ("核心契约", r"^##\s+.*(契约|接口|状态流|Contract)"),
    ("边界与失败模式", r"^##\s+.*(边界|失败模式|异常|Edge|Failure)"),
    ("验收标准", r"^##\s+.*(验收标准|Acceptance|AC)"),
    ("实施计划", r"^##\s+.*(实施计划|计划|步骤|Plan)"),
]

PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME|FILL:)\b|待定|待补充|\{\{[^}]+\}\}", re.I)
WEASEL_WORDS = [
    "尽量快", "适当优化", "合理处理", "体验流畅", "优雅降级", "差不多",
    "性能良好", "安全可靠", "按需调整", "友好提示", "尽可能",
]


def lint_spec(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    findings: list[dict] = []

    def add(sev: str, rule: str, lineno: int, msg: str) -> None:
        findings.append({"severity": sev, "rule": rule, "line": lineno, "detail": msg})

    for label, pattern in REQUIRED_SECTIONS:
        if not re.search(pattern, text, flags=re.M | re.I):
            add("ERROR", "missing-section", 1, f"缺少必填章节「{label}」")

    if not re.search(r"否决|备选|Alternative|Rejected", text, flags=re.I):
        add("ERROR", "missing-rejected-option", 1, "方案取舍中未写明至少 1 个被否决的备选方案及理由")

    ac_items = re.findall(r"^\s*[-*]\s*\[\s*[xX ]?\s*\]|\bAC\d+\b", text, flags=re.M)
    if len(ac_items) < 2:
        add("ERROR", "insufficient-ac", 1, f"可证伪验收标准过少（检测到 {len(ac_items)} 条，至少需要 2 条含正常与异常场景）")

    plan_files = re.findall(r"`[^`\s]+\.[a-zA-Z0-9]{1,8}`", text)
    if not plan_files:
        add("WARN", "plan-missing-files", 1, "实施计划未列出具体反引号文件路径，可能粒度过粗")

    in_code = False
    for idx, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        pm = PLACEHOLDER_RE.search(line)
        if pm:
            add("ERROR", "placeholder-left", idx, f"残留未填占位符「{pm.group(0)}」")
        for w in WEASEL_WORDS:
            if w in line:
                add("WARN", "weasel-word", idx, f"含不可证伪模糊词「{w}」，请改为具体量化指标或可观察行为")

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="spec.md 完整性与可证伪性静态质检")
    parser.add_argument("spec_file", help="规格卡文件路径")
    parser.add_argument("--strict", action="store_true", help="将 WARN 也视为失败")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    path = Path(args.spec_file)
    if not path.is_file():
        print(f"文件不存在：{path}", file=sys.stderr)
        return 2

    findings = lint_spec(path)
    errors = [f for f in findings if f["severity"] == "ERROR"]
    warns = [f for f in findings if f["severity"] == "WARN"]

    if args.json:
        print(json.dumps({
            "file": str(path),
            "errors": len(errors),
            "warnings": len(warns),
            "findings": findings,
        }, ensure_ascii=False, indent=2))
    else:
        print(f"[{path}] ERROR: {len(errors)} | WARN: {len(warns)}")
        for f in findings:
            print(f"[{f['severity']}] L{f['line']} ({f['rule']}) — {f['detail']}")
        if not findings:
            print("PASS 规格卡结构齐全且无明显模糊词。")

    return 1 if (errors or (args.strict and warns)) else 0


if __name__ == "__main__":
    sys.exit(main())
