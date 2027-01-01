#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""suite_smoke_test.py — 全技能集一键自检（全员 smoke + 路由可达 + 跨技能触发词冲突检测）。

用法：
    python scripts/suite_smoke_test.py
    python scripts/suite_smoke_test.py --suite path/to/dev-skill-suite
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

EXPECTED_SKILLS = [
    "spec-forge",
    "bug-hunter",
    "perf-doctor",
    "code-craft",
    "ui-polish",
    "jiu-jiu-wei-gong",
]


def extract_trigger_phrases(skill_md: Path) -> set[str]:
    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    end = next((i for i, ln in enumerate(lines[1:], 1) if ln.strip() == "---"), 0)
    fm = "\n".join(lines[:end])
    # 只提取「不适用」之前的触发语句中的书名号词组
    before_exclude = fm.split("不适用")[0]
    return set(re.findall(r"「([^」]+)」", before_exclude))


def main() -> int:
    parser = argparse.ArgumentParser(description="dev-skill-suite 全套件自检")
    parser.add_argument("--suite", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args()

    suite = Path(args.suite).resolve()
    skills_dir = suite / "skills"
    failures: list[str] = []

    print(f"=== 套件自检：{suite} ===\n")

    # 1. 套件根文件检查
    for rel in ("README.md", "SUITE_ROUTER.md", "STRESS_TESTS.md", "scripts/install_suite.py", "scripts/suite_smoke_test.py"):
        if not (suite / rel).is_file():
            failures.append(f"缺少套件文件：{rel}")
            print(f"FAIL 缺少 {rel}")
        else:
            print(f"PASS 存在 {rel}")

    router_path = suite / "SUITE_ROUTER.md"
    if router_path.is_file():
        r_lines = router_path.read_text(encoding="utf-8").splitlines()
        if len(r_lines) <= 60:
            print(f"PASS SUITE_ROUTER.md <= 60 行（当前 {len(r_lines)}）")
        else:
            failures.append(f"SUITE_ROUTER.md 超出 60 行（当前 {len(r_lines)}）")
            print(f"FAIL SUITE_ROUTER.md 超出 60 行（当前 {len(r_lines)}）")
        r_text = "\n".join(r_lines)
        for name in EXPECTED_SKILLS:
            if f"`{name}`" in r_text:
                print(f"PASS SUITE_ROUTER.md 已路由 `{name}`")
            else:
                failures.append(f"SUITE_ROUTER.md 未路由 `{name}`")
                print(f"FAIL SUITE_ROUTER.md 未路由 `{name}`")

    # 2. 逐技能跑 smoke_test.py + 收集触发词
    phrase_owners: dict[str, list[str]] = defaultdict(list)
    print("")
    for name in EXPECTED_SKILLS:
        sdir = skills_dir / name
        smoke = sdir / "scripts" / "smoke_test.py"
        if not smoke.is_file():
            failures.append(f"{name} 缺少 scripts/smoke_test.py")
            print(f"FAIL {name}: 缺少 smoke_test.py")
            continue
        proc = subprocess.run(
            [sys.executable, str(smoke)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        summary_line = [ln for ln in proc.stdout.splitlines() if ln.strip()][-1] if proc.stdout.strip() else ""
        if proc.returncode == 0:
            print(f"PASS 技能 `{name}` smoke_test: {summary_line}")
        else:
            failures.append(f"技能 `{name}` smoke_test 失败")
            print(f"FAIL 技能 `{name}` smoke_test:\n{proc.stdout}\n{proc.stderr}")

        for ph in extract_trigger_phrases(sdir / "SKILL.md"):
            phrase_owners[ph].append(name)

    # 3. 跨技能触发词冲突检测
    print("")
    collisions = {ph: owners for ph, owners in phrase_owners.items() if len(owners) > 1}
    if collisions:
        for ph, owners in sorted(collisions.items()):
            msg = f"触发词「{ph}」在多个技能重复：{', '.join(owners)}"
            failures.append(msg)
            print(f"FAIL {msg}")
    else:
        print(f"PASS 跨技能触发词零冲突（已检查 {len(phrase_owners)} 个触发短语）")

    # 4. 全套件 CSV / JSON 数据文件完整性校验
    for csv_file in sorted(suite.rglob("*.csv")):
        with csv_file.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        bad = [i + 2 for i, r in enumerate(rows) if (None in r) or any(v is None for v in r.values())]
        if rows and not bad:
            print(f"PASS CSV 完整：{csv_file.relative_to(suite)}（{len(rows)} 行）")
        else:
            msg = f"CSV 列错位或为空：{csv_file.relative_to(suite)}（行 {bad}）"
            failures.append(msg)
            print(f"FAIL {msg}")

    for json_file in sorted(suite.rglob("*.json")):
        try:
            json.loads(json_file.read_text(encoding="utf-8"))
            print(f"PASS JSON 合法：{json_file.relative_to(suite)}")
        except json.JSONDecodeError as exc:
            msg = f"JSON 语法错误：{json_file.relative_to(suite)} ({exc})"
            failures.append(msg)
            print(f"FAIL {msg}")

    # 5. 全套件所有脚本语法编译 + CLI --help 实跑检查（拦截 argparse 格式化/语法运行时崩溃）
    for script in sorted(suite.rglob("*.py")):
        rel = script.relative_to(suite)
        try:
            compile(script.read_text(encoding="utf-8"), str(script), "exec")
        except SyntaxError as exc:
            failures.append(f"{rel} 语法错误：{exc}")
            print(f"FAIL {rel} 语法错误：{exc}")
            continue
        hp = subprocess.run(
            [sys.executable, str(script), "--help"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if hp.returncode == 0:
            print(f"PASS CLI --help: {rel}")
        else:
            failures.append(f"{rel} --help 失败 (rc={hp.returncode})")
            print(f"FAIL CLI --help: {rel} -> {hp.stderr.strip()[:200]}")

    # 6. 全套件各技能 Markdown 内部引用断链检查
    broken_refs = []
    for md in sorted((suite / "skills").rglob("*.md")):
        parts = md.relative_to(suite).parts
        base = suite / parts[0] / parts[1]
        for m in re.findall(r"`([^`]+)`", md.read_text(encoding="utf-8")):
            val = m.strip().replace("<本技能目录>/", "").split("#", 1)[0]
            if val.startswith(("references/", "scripts/", "data/", "agents/")) and " " not in val and "*" not in val and "<" not in val:
                if not (base / val).exists():
                    broken_refs.append(f"{md.relative_to(suite)} -> {val}")
    if broken_refs:
        for b in broken_refs:
            failures.append(f"断链引用：{b}")
            print(f"FAIL 断链引用：{b}")
    else:
        print("PASS 全技能 Markdown 内部路径零断链")

    # 7. 双宿主 agents/*.yaml 与 SKILL.md 行数红线（≤100 行）总检
    host_issues = []
    for name in EXPECTED_SKILLS:
        sdir = skills_dir / name
        skill_lines = len((sdir / "SKILL.md").read_text(encoding="utf-8").splitlines())
        if skill_lines > 100:
            host_issues.append(f"{name}/SKILL.md 超出 100 行（当前 {skill_lines}）")
        for host_yaml in ("agents/openai.yaml", "agents/doubao.yaml"):
            yp = sdir / host_yaml
            if not yp.is_file():
                host_issues.append(f"{name} 缺少 {host_yaml}")
                continue
            ytext = yp.read_text(encoding="utf-8")
            for key in ("display_name:", "short_description:", "default_prompt:"):
                if key not in ytext:
                    host_issues.append(f"{name}/{host_yaml} 缺少字段 {key}")
    if host_issues:
        for issue in host_issues:
            failures.append(issue)
            print(f"FAIL {issue}")
    else:
        print(f"PASS 全技能 SKILL.md <= 100 行且双宿主 agents/*.yaml 完整（{len(EXPECTED_SKILLS) * 2} 份）")

    print(f"\n=== 结果：{len(EXPECTED_SKILLS)} 个技能检查完毕，{len(failures)} 项失败 ===")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
