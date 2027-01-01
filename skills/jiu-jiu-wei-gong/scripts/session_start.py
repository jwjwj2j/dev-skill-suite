#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""session_start.py — 在 SessionStart / clear / compact 后把技能重新注入上下文。"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def build_reminder(skill: Path, compact: bool) -> str:
    head = (
        "【久久为功 · 会话自动提醒】\n"
        "本任务若是非琐碎代码任务，在说「完成 / 搞定 / 测试都过了」之前，"
        "必须读下面的 SKILL.md 与 references/protocol.md，按六节收口并跑 run_gates.py。\n"
        "跳过：纯问答、纯检索、纯方案评审（归 spec-forge）、只改格式/注释/依赖版本。\n"
    )
    if compact:
        return head + f"\n技能目录：{skill}\n先读：{skill / 'SKILL.md'} 与 {skill / 'references/protocol.md'}\n"
    return head + "\n--- SKILL.md ---\n" + (skill / "SKILL.md").read_text(encoding="utf-8") + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--harness", choices=["claude-code", "cursor", "generic"], default="generic")
    parser.add_argument("--compact", action="store_true")
    parser.add_argument("--skill", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args()

    skill = Path(args.skill).resolve()
    if not (skill / "SKILL.md").is_file():
        print(json.dumps({"error": f"SKILL.md not found: {skill}"}, ensure_ascii=False))
        return 1

    content = build_reminder(skill, args.compact)
    if args.harness == "claude-code":
        payload = {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": content}}
    elif args.harness == "cursor":
        payload = {"additional_context": content}
    else:
        payload = {"additionalContext": content}
    print(json.dumps(payload, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
