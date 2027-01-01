#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""install_global_shell.py — 把「久久为功」薄壳写入全局 AGENTS/CLAUDE 入口（默认 dry-run）。"""

from __future__ import annotations

import argparse
from pathlib import Path

BEGIN = "<!-- JIUJIUWEIGONG:BEGIN -->"
END = "<!-- JIUJIUWEIGONG:END -->"

CANDIDATES = [
    Path.home() / ".claude" / "CLAUDE.md",
    Path.home() / ".codex" / "AGENTS.md",
    Path.home() / ".agents" / "AGENTS.md",
    Path.home() / ".gemini" / "GEMINI.md",
]


def shell_text(skill: Path) -> str:
    s = str(skill)
    return f"""{BEGIN}
# 久久为功 · 薄壳（≤60 行）

本工作区所有**非琐碎代码任务**，在说「完成 / 搞定 / 测试都过了」之前，必须激活 `jiu-jiu-wei-gong`。技能目录：`{s}`。

## Quick Routing

| 任务 | Required reads | Workflow |
|---|---|---|
| 收尾 / 自审（默认） | `{s}/SKILL.md` + `{s}/references/protocol.md` | 六节全套（按体量/风险定单审或双审） |
| 快档（单文件、<20 行、无新控制流、非高风险面） | `{s}/references/protocol.md` §二/三 + `{s}/references/ten-questions.md` 第 1/2/5 问 | 快档 |
| 只审查不改（别人的仓 / 只读 / 没授权） | `{s}/references/protocol.md` §一–五、六 | 第五步只出修法 |
| Other / 拿不准 | `{s}/references/protocol.md` | 全套，不猜 |

跳过：纯问答、纯检索、纯方案/架构评审（转 `spec-forge`）、只改格式/注释/依赖版本。

## Auto-Triggers

- **同一会话开新任务** → 重读 `{s}/SKILL.md` + `{s}/references/protocol.md`，重新定档。
- **改动代码后 / 提交前 / 交付前** → 跑 `audit_scope.py` + 六节 + `run_gates.py`，报告落盘。
- **失焦、重开、性能类改动** → 先查 `{s}/references/gotchas.md` 的 #1–#4。

## Red Flags — STOP

- 「这次改动很小，不用全套」→ 先跑 `{s}/scripts/audit_scope.py` 再定档。
- 「测试 / 构建都过了」→ 贴 `{s}/scripts/run_gates.py` 新鲜退出码，并查第 10 问。
- 「这个输入不可能」→ 写不出具名保护者就是隐患。
- 「报告先不写」→ 没有附录表，「全跑过了」无法证伪。
{END}
"""


def replace_block(text: str, block: str) -> str:
    if BEGIN in text and END in text:
        start = text.index(BEGIN)
        end = text.index(END, start) + len(END)
        return text[:start] + block.strip() + text[end:]
    return text.rstrip() + "\n\n" + block.strip() + "\n"


def remove_block(text: str) -> str:
    if BEGIN not in text or END not in text:
        return text
    start = text.index(BEGIN)
    end = text.index(END, start) + len(END)
    return (text[:start] + text[end:]).strip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skill", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--target", action="append", default=[])
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--create", action="store_true")
    parser.add_argument("--remove", action="store_true")
    args = parser.parse_args()

    skill = Path(args.skill).resolve()
    if not (skill / "SKILL.md").is_file():
        print(f"SKILL.md 不存在：{skill}")
        return 1
    block = shell_text(skill)

    targets = [Path(t).expanduser() for t in args.target]
    if args.all:
        targets.extend(p for p in CANDIDATES if (args.create or p.is_file()) and p not in targets)
    if not targets or not args.write:
        print(block)
        return 0

    for p in targets:
        if not p.exists() and not args.create:
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        old = p.read_text(encoding="utf-8") if p.exists() else ""
        p.write_text(remove_block(old) if args.remove else replace_block(old, block), encoding="utf-8")
        print(("已移除" if args.remove else "已写入") + f"：{p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
