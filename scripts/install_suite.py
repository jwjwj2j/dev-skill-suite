#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""install_suite.py — 通用工程技能集一键移植/挂载/安装工具（默认 dry-run）。

用法：
  # 1. 挂载到目标项目 .agents/skills.json（零拷贝，支持 Antigravity 等宿主）
  python scripts/install_suite.py --mode mount --project /path/to/repo --write

  # 2. 完整复制 6 个技能到目标目录（如另一项目 .agents/skills、豆包 .user_skills、~/.claude/skills）
  python scripts/install_suite.py --mode copy --target /path/to/skills --write

  # 3. 把 <=60 行总控薄壳幂等写入 AGENTS.md / CLAUDE.md / GEMINI.md
  python scripts/install_suite.py --install-router --target /path/to/AGENTS.md --write --create
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path

BEGIN = "<!-- DEV_SKILL_SUITE:BEGIN -->"
END = "<!-- DEV_SKILL_SUITE:END -->"


def upsert_router(old_text: str, block: str) -> str:
    if BEGIN in old_text and END in old_text:
        start = old_text.index(BEGIN)
        end = old_text.index(END, start) + len(END)
        return old_text[:start] + block.strip() + old_text[end:]
    if not old_text.strip():
        return block.strip() + "\n"
    return old_text.rstrip() + "\n\n" + block.strip() + "\n"


def mount_to_project(suite_root: Path, project_dir: Path, write: bool) -> int:
    skills_src = (suite_root / "skills").resolve()
    project_root = project_dir.resolve()
    cfg_path = project_root / ".agents" / "skills.json"

    try:
        rel = os.path.relpath(skills_src, project_root).replace("\\", "/")
        entry_path = rel if not rel.startswith("..") else str(skills_src).replace("\\", "/")
    except ValueError:
        entry_path = str(skills_src).replace("\\", "/")

    data: dict = {"entries": []}
    if cfg_path.is_file():
        try:
            loaded = json.loads(cfg_path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                data = loaded
        except json.JSONDecodeError:
            print(f"现有 {cfg_path} 不是合法 JSON，请先手工修复。", file=sys.stderr)
            return 1

    entries = data.setdefault("entries", [])
    if not any(isinstance(e, dict) and e.get("path") == entry_path for e in entries):
        entries.append({"path": entry_path})

    rendered = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if not write:
        print(f"[dry-run] 将写入 {cfg_path}：\n{rendered}")
        return 0

    cfg_path.parent.mkdir(parents=True, exist_ok=True)
    cfg_path.write_text(rendered, encoding="utf-8")
    print(f"已挂载技能集到：{cfg_path}（entry={entry_path}）")
    return 0


def copy_to_target(suite_root: Path, target_dir: Path, write: bool) -> int:
    skills_src = suite_root / "skills"
    skill_dirs = sorted(p for p in skills_src.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    if not skill_dirs:
        print(f"未在 {skills_src} 下找到任何技能目录。", file=sys.stderr)
        return 1

    dest_root = target_dir.expanduser().resolve()
    if not write:
        print(f"[dry-run] 将把 {len(skill_dirs)} 个技能同步复制到 {dest_root}：")
        for s in skill_dirs:
            print(f"  - {s.name} -> {dest_root / s.name}")
        return 0

    dest_root.mkdir(parents=True, exist_ok=True)
    for s in skill_dirs:
        dst = dest_root / s.name
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(s, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        print(f"已同步：{dst}")
    return 0


def install_router(suite_root: Path, target_file: Path, write: bool, create: bool) -> int:
    router_src = suite_root / "SUITE_ROUTER.md"
    if not router_src.is_file():
        print(f"缺少 {router_src}", file=sys.stderr)
        return 1
    block = router_src.read_text(encoding="utf-8")
    target = target_file.expanduser().resolve()

    if not write:
        status = "存在（将幂等更新块）" if target.is_file() else ("将创建" if create else "不存在（需加 --create）")
        print(f"[dry-run] 目标入口：{target} [{status}]")
        return 0

    if not target.exists() and not create:
        print(f"目标不存在且未指定 --create：{target}", file=sys.stderr)
        return 1

    target.parent.mkdir(parents=True, exist_ok=True)
    old = target.read_text(encoding="utf-8") if target.is_file() else ""
    target.write_text(upsert_router(old, block), encoding="utf-8")
    print(f"已写入总控路由壳：{target}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="dev-skill-suite 一键移植/挂载工具（默认 dry-run）")
    parser.add_argument("--suite", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--mode", choices=["mount", "copy"], help="mount=注册 .agents/skills.json；copy=完整复制 6 技能")
    parser.add_argument("--project", help="--mode mount 时的目标项目根目录")
    parser.add_argument("--target", help="--mode copy 时的目标 skills 目录，或 --install-router 时的目标文档路径")
    parser.add_argument("--install-router", action="store_true", help="将 SUITE_ROUTER.md 幂等写入指定入口文件")
    parser.add_argument("--write", action="store_true", help="执行实际写盘（默认 dry-run）")
    parser.add_argument("--create", action="store_true", help="--install-router 目标文件不存在时创建")
    args = parser.parse_args()

    suite_root = Path(args.suite).resolve()
    if args.mode == "mount":
        if not args.project:
            print("参数错误：--mode mount 需要指定 --project。", file=sys.stderr)
            return 2
        return mount_to_project(suite_root, Path(args.project), args.write)
    if args.mode == "copy":
        if not args.target:
            print("参数错误：--mode copy 需要指定 --target。", file=sys.stderr)
            return 2
        return copy_to_target(suite_root, Path(args.target), args.write)
    if args.install_router:
        if not args.target:
            print("参数错误：--install-router 需要指定 --target。", file=sys.stderr)
            return 2
        return install_router(suite_root, Path(args.target), args.write, args.create)

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
