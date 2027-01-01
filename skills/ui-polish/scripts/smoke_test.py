#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""smoke_test.py — ui-polish (v2) 技能结构与引用自检。"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED = [
    "SKILL.md",
    "agents/doubao.yaml",
    "agents/openai.yaml",
    "data/styles.csv",
    "data/palettes.csv",
    "data/typography.csv",
    "data/anti_slop.csv",
    "data/catalog/NOTICE-MIT.txt",
    "data/catalog/colors.csv",
    "data/catalog/styles.csv",
    "data/catalog/typography.csv",
    "data/catalog/charts.csv",
    "data/catalog/ux-guidelines.csv",
    "data/catalog/landing.csv",
    "data/catalog/motion.csv",
    "data/catalog/design-systems.csv",
    "data/catalog/spacing-systems.csv",
    "data/catalog/interaction-recipes.csv",
    "references/design-core.md",
    "references/art-direction.md",
    "references/software-ui.md",
    "references/game-ui.md",
    "references/design-systems.md",
    "references/treasure-atlas.md",
    "references/component-rules.md",
    "references/review-report.md",
    "references/gotchas.md",
    "scripts/design_search.py",
    "scripts/contrast_check.py",
    "scripts/ui_lint.py",
    "scripts/visual_capture.py",
    "scripts/visual_capture.mjs",
    "scripts/smoke_test.py",
]

TRIGGER_WORDS = ["界面丑", "做好看", "美化", "高级感", "配色", "HUD", "廉价"]
EXCLUDE_WORDS = ["纯功能", "纯性能", "jiu-jiu-wei-gong", "Logo", "海报"]
DISPLAY_NAME = "界面美学打磨"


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
    check("name: ui-polish" in fm, "frontmatter name")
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
    for match in re.findall(r"`([^`]+)`", skill):
        value = match.strip().split("#", 1)[0]
        if value.startswith(("references/", "scripts/")) and " " not in value:
            referenced.add(value)
    for rel in sorted(referenced):
        check((root / rel).exists(), f"引用可达 {rel}")

    core = (root / "references/design-core.md").read_text(encoding="utf-8")
    for heading in ["## 目录", "风格锚点", "层级", "间距", "字体", "色彩", "质感", "动效", "一致性", "打磨流程"]:
        check(heading in core, f"design-core.md 含「{heading}」")

    art = (root / "references/art-direction.md").read_text(encoding="utf-8")
    recipe_count = len(re.findall(r"^### 配方 \d+", art, flags=re.M))
    check(recipe_count >= 6, f"art-direction.md 高定配方 >= 6（当前 {recipe_count}）")

    for rel, minimum in (("references/software-ui.md", 8), ("references/game-ui.md", 6)):
        text = (root / rel).read_text(encoding="utf-8")
        count = len(re.findall(r"^### ❌", text, flags=re.M))
        check(count >= minimum, f"{rel} 反例 >= {minimum}（当前 {count}）")

    report = (root / "references/review-report.md").read_text(encoding="utf-8")
    for token in ["配方与锚点：", "检查表", "A–F", "前后对比", "contrast_check.py", "ui_lint.py"]:
        check(token in report, f"review-report.md 含「{token}」")

    got = (root / "references/gotchas.md").read_text(encoding="utf-8")
    got_count = len(re.findall(r"^## \d+\s", got, flags=re.M))
    check(got_count >= 5, f"gotchas.md 真实坑 >= 5（当前 {got_count}）")

    cr = (root / "references/component-rules.md").read_text(encoding="utf-8")
    cr_sections = len(re.findall(r"^## [一二三四五六七八九十]+、", cr, flags=re.M))
    check(cr_sections >= 8, f"component-rules.md 组件族章节 >= 8（当前 {cr_sections}）")

    # Functional regression check on ui_lint.py (rm-transition-none catches dangerous transition: none)
    import importlib.util, tempfile
    spec = importlib.util.spec_from_file_location("ui_lint_mod", root / "scripts/ui_lint.py")
    ui_lint_mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(ui_lint_mod)
    with tempfile.NamedTemporaryFile("w", suffix=".css", encoding="utf-8", delete=False) as tf:
        tf.write("@media (prefers-reduced-motion: reduce) { .x { transition: none; } }\n")
        bad_css = Path(tf.name)
    try:
        bad_rules = {f["rule"] for f in ui_lint_mod.lint_file(bad_css)}
        check("rm-transition-none" in bad_rules, "ui_lint.py 拦截 rm-transition-none")
    finally:
        bad_css.unlink(missing_ok=True)

    import csv
    for csv_path in sorted(root.joinpath("data").rglob("*.csv")):
        rel_csv = csv_path.relative_to(root).as_posix()
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        malformed = [i + 2 for i, r in enumerate(rows) if (None in r) or any(v is None for v in r.values())]
        check(len(rows) > 0 and not malformed, f"{rel_csv} CSV 列对齐无错位（{len(rows)} 行）")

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
