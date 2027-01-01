#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""triage_check.py — 校验排障记录 bug-triage.md 的证据完整性。

用法：
    python scripts/triage_check.py bug-triage.md
    python scripts/triage_check.py bug-triage.md --strict --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    ("故障现象与复现步骤", r"^##\s+.*(现象|复现|Repro)"),
    ("排查证据与根因分析", r"^##\s+.*(根因|证据|Root Cause)"),
    ("修复方案与红→绿验证", r"^##\s+.*(修复|验证|Fix|Verify)"),
    ("全仓同类扫描", r"^##\s+.*(同类|扫描|Sweep|Similar)"),
]

PLACEHOLDER_RE = re.compile(r"\b(TODO|TBD|FIXME|FILL:)\b|待补充|\{\{[^}]+\}\}", re.I)
HANDWAVE_WORDS = ["大概是", "可能是", "猜测是", "加了个兜底", "暂时绕过", "应该好了", "手动测了下"]


def check_triage(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    findings: list[dict] = []

    def add(sev: str, rule: str, lineno: int, msg: str) -> None:
        findings.append({"severity": sev, "rule": rule, "line": lineno, "detail": msg})

    for label, pat in REQUIRED_SECTIONS:
        if not re.search(pat, text, flags=re.M | re.I):
            add("ERROR", "missing-section", 1, f"缺少必填章节「{label}」")

    if not re.search(r"根因|Root Cause", text, flags=re.I):
        add("ERROR", "missing-root-cause", 1, "未明确写出根因（Root Cause）")

    if not re.search(r"FAIL|红|报错|复现", text, flags=re.I) or not re.search(r"PASS|绿|exit 0", text, flags=re.I):
        add("ERROR", "missing-red-green", 1, "缺少「修前红 / 修后绿（或 exit 0）」的闭环验证证据")

    if not re.search(r"`[^`\s]+:\d+`|\b[\w./-]+\.[a-zA-Z0-9]{1,6}:\d+", text):
        add("WARN", "missing-line-ref", 1, "未引用具体代码位置（路径:行）")

    for idx, line in enumerate(lines, 1):
        pm = PLACEHOLDER_RE.search(line)
        if pm:
            add("ERROR", "placeholder-left", idx, f"残留未填占位符「{pm.group(0)}」")
        for w in HANDWAVE_WORDS:
            if w in line:
                add("WARN", "handwave-word", idx, f"含可疑敷衍/猜测措辞「{w}」，请替换为确定性证据")

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="排障记录证据完整性校验")
    parser.add_argument("triage_file", help="bug-triage.md 文件路径")
    parser.add_argument("--strict", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    path = Path(args.triage_file)
    if not path.is_file():
        print(f"文件不存在：{path}", file=sys.stderr)
        return 2

    findings = check_triage(path)
    errors = [f for f in findings if f["severity"] == "ERROR"]
    warns = [f for f in findings if f["severity"] == "WARN"]

    if args.json:
        print(json.dumps({"file": str(path), "errors": len(errors), "warnings": len(warns), "findings": findings}, ensure_ascii=False, indent=2))
    else:
        print(f"[{path}] ERROR: {len(errors)} | WARN: {len(warns)}")
        for f in findings:
            print(f"[{f['severity']}] L{f['line']} ({f['rule']}) — {f['detail']}")
        if not findings:
            print("PASS 排障记录证据完整。")

    return 1 if (errors or (args.strict and warns)) else 0


if __name__ == "__main__":
    sys.exit(main())
