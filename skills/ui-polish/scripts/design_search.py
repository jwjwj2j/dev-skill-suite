#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""design_search.py — 本地零依赖 BM25 设计知识检索引擎 & DESIGN.md 生成器（686 条中英双语知识库）。

融合本地精选高定配方（data/*.csv：68 条中英排版/游戏HUD/精准表面阶梯）与扩展素材库
（data/catalog/*.csv：618 条 — 194 行业色板、89 风格、74 字体配对、25 图表规则、141 UX 准则、34 落地页、20 动效、18 主流设计系统与游戏 UI 框架、6 大厂间距规范、17 套交互与工程配方）。

用法：
    python scripts/design_search.py "深色 开发工作台 控制台"
    python scripts/design_search.py "动作游戏 弹幕 HUD 赛博" --init-design-md DESIGN.md
    python scripts/design_search.py "fintech analytics dashboard" --domain colors --top 5
    python scripts/design_search.py "liquid glass apple hig" --domain systems --top 3
    python scripts/design_search.py "unreal umg mvvm gamepad" --domain systems --top 3
    python scripts/design_search.py "time series latency trend" --domain charts --top 3
    python scripts/design_search.py "keyboard focus accessibility" --domain ux --top 5
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
CATALOG_DIR = DATA_DIR / "catalog"
ASCII_TOKEN_RE = re.compile(r"[a-z0-9_+#-]+", re.I)
CJK_RUN_RE = re.compile(r"[\u4e00-\u9fff]+")

# 常见中英文检索词桥接，让中文查询也能高精度命中英文行业素材库
CJK_EN_ALIASES: dict[str, str] = {
    "控制台": "dashboard console admin saas",
    "仪表盘": "dashboard analytics chart metrics",
    "监控": "monitoring observability telemetry sre dashboard",
    "后台": "admin dashboard enterprise saas table",
    "落地页": "landing hero saas marketing conversion",
    "官网": "landing homepage corporate brand",
    "金融": "fintech finance banking trading billing",
    "医疗": "medical healthcare clinic health",
    "电商": "ecommerce shop store checkout retail",
    "教育": "education learning course edtech",
    "博客": "blog editorial reading article content",
    "深色": "dark mode obsidian slate",
    "浅色": "light clean minimal swiss",
    "图表": "chart graph trend sparkline bar visualization",
    "表单": "form input validation accessibility",
    "动效": "motion animation transition easing entrance hover micro",
    "悬停": "hover micro-interaction button card transition",
    "弹窗": "modal dialog drawer transition entrance",
    "入场": "entrance reveal fade stagger scroll",
    "微交互": "micro interaction hover feedback spring",
    "无障碍": "accessibility focus contrast aria keyboard",
    "游戏": "game gaming arcade hud rpg",
    "谷歌": "google material design m3 expressive",
    "苹果": "apple hig liquid glass macos ios",
    "微软": "microsoft fluent windows m365",
    "蚂蚁": "ant design antd enterprise react",
    "电商后台": "shopify polaris ecommerce admin merchant",
    "虚幻": "unreal engine umg common ui mvvm",
    "组件库": "component library shadcn mantine ant design polaris",
    "设计系统": "design system token tailwind material fluent carbon polaris hig",
    "令牌": "token theme css variables @theme seed map alias",
    "中间件": "middleware noesisgui coherent gameface xaml",
    "血条": "health bar hud game ui",
    "背包": "inventory slot rpg game ui",
    "手柄": "gamepad controller focus navigation",
    "间距": "spacing scale gutter margin gap 4px 8px",
    "栅格": "grid column 12 24 row col",
    "断点": "breakpoint compact medium expanded large xl",
    "液态玻璃": "liquid glass apple translucent refraction search nav",
    "拖拽": "drag drop upload dropzone filetrigger stack",
    "水波纹": "ripple copy button green check sandpack preview",
    "液态金属": "liquid metal shader silver cobalt amber pearl",
    "扇形": "fan stack poker 3d tilt glare card",
    "提示词": "ai prompt recipe component registry keyframery",
    "折叠屏": "iphone duo foldable reserved region arrangementview split",
    "审批": "approval human in the loop data-agent-hidden confirm safety",
    "虚拟化": "virtualizer listlayout gridlayout anchorTo table performance",
    "脱敏": "redaction mask phone email id privacy antd",
    "暗黑": "dark mode color-scheme oklch custom-variant next-themes",
    "聚焦环": "focus ring outline-hidden focus-visible offset +2px atlassian",
    "无头": "headless radix base ui react aria ui sdk primitives",
    "日历": "calendar date picker timezone hydration react-day-picker",
    "选择器": "select combobox autocomplete listbox popover",
    "抽屉": "drawer sheet base ui swipeDirection vaul migration",
    "气泡": "popover tooltip hover-card transform-origin collision",
    "徽标": "badge status dot count notification",
    "空状态": "empty state fallback announce action",
    "骨架屏": "skeleton shimmer loading reduced motion aria-busy",
    "开关": "switch toggle toggle-group spacing checked",
    "滑块": "slider pointerdown thumb range minStepsBetweenThumbs",
    "面包屑": "breadcrumb navigation current page aria-label",
    "分页": "pagination page next previous rtl",
    "测试": "playwright testing animations disabled reducedMotion toBeFocused",
}

CATALOG_DOMAINS: dict[str, dict] = {
    "colors": {
        "file": "colors.csv",
        "fields": ["Product Type", "Notes"],
        "summary": ["Product Type", "Primary", "Background", "Card", "Foreground", "Muted Foreground", "Accent", "Destructive", "Notes"],
    },
    "styles": {
        "file": "styles.csv",
        "fields": ["Style Category", "Type", "Keywords", "Best For", "AI Prompt Keywords", "Aliases"],
        "summary": ["Style Category", "Type", "Best For", "Do Not Use For", "Primary Colors", "Effects & Animation", "Accessibility"],
    },
    "typography": {
        "file": "typography.csv",
        "fields": ["Font Pairing Name", "Category", "Heading Font", "Body Font", "Mood/Style Keywords", "Best For"],
        "summary": ["Font Pairing Name", "Category", "Heading Font", "Body Font", "Best For", "Notes"],
    },
    "charts": {
        "file": "charts.csv",
        "fields": ["Data Type", "Keywords", "Best Chart Type", "When to Use"],
        "summary": ["Data Type", "Best Chart Type", "Secondary Options", "When to Use", "When NOT to Use", "Color Guidance", "Accessibility Notes"],
    },
    "ux": {
        "file": "ux-guidelines.csv",
        "fields": ["Category", "Issue", "Platform", "Description", "Do", "Don't"],
        "summary": ["Category", "Issue", "Severity", "Do", "Don't"],
    },
    "landing": {
        "file": "landing.csv",
        "fields": ["Pattern Name", "Keywords", "Section Order", "Primary CTA Placement", "Conversion Optimization"],
        "summary": ["Pattern Name", "Section Order", "Primary CTA Placement", "Color Strategy", "Conversion Optimization"],
    },
    "motion": {
        "file": "motion.csv",
        "fields": ["Category", "Intensity Tier", "Keywords", "Trigger", "Do"],
        "summary": ["Category", "Intensity Tier", "Trigger", "Duration", "Easing", "Do", "Don't"],
    },
    "systems": {
        "file": "design-systems.csv",
        "fields": ["id", "name", "category", "kind", "token_architecture", "layout_grid", "best_for", "keywords"],
        "summary": ["name", "category", "kind", "url", "token_architecture", "layout_grid", "motion_system", "a11y_focus", "avoid"],
    },
    "spacing": {
        "file": "spacing-systems.csv",
        "fields": ["id", "name", "base_unit", "scale_tokens", "grid_system", "breakpoints", "usage_tiers", "layout_rules", "keywords"],
        "summary": ["id", "name", "url", "base_unit", "scale_tokens", "grid_system", "breakpoints", "usage_tiers", "layout_rules", "anti_patterns"],
    },
    "recipes": {
        "file": "interaction-recipes.csv",
        "fields": ["id", "title", "scenario", "library", "package", "key_props", "ai_prompt", "keywords"],
        "summary": ["id", "title", "scenario", "library", "package", "url", "install_cmd", "key_props", "ai_prompt", "a11y_reduced_motion", "avoid"],
    },
}


def expand_query(query: str) -> str:
    extras = [en for zh, en in CJK_EN_ALIASES.items() if zh in query]
    return query + (" " + " ".join(extras) if extras else "")


def tokenize(text: str) -> list[str]:
    """中英混合分词：英文按词切分，中文按单字 + 二元组切分，零外部依赖。"""
    low = text.lower()
    tokens = ASCII_TOKEN_RE.findall(low)
    for run in CJK_RUN_RE.findall(low):
        if len(run) == 1:
            tokens.append(run)
        else:
            tokens.extend(list(run))
            tokens.extend(run[i : i + 2] for i in range(len(run) - 1))
    return tokens


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def bm25_rank(
    query: str,
    rows: list[dict[str, str]],
    fields: list[str],
    top_k: int = 3,
    k1: float = 1.5,
    b: float = 0.75,
) -> list[tuple[float, dict[str, str]]]:
    if not rows:
        return []
    q_tokens = tokenize(query)
    if not q_tokens:
        return [(0.0, r) for r in rows[:top_k]]

    docs = [tokenize(" ".join(r.get(f, "") for f in fields)) for r in rows]
    n_docs = len(docs)
    avg_dl = sum(len(d) for d in docs) / max(1, n_docs)

    df: Counter[str] = Counter()
    for d in docs:
        for t in set(d):
            df[t] += 1

    scored: list[tuple[float, dict[str, str]]] = []
    for row, doc in zip(rows, docs):
        tf = Counter(doc)
        dl = len(doc) or 1
        score = 0.0
        for qt in q_tokens:
            if qt not in tf:
                continue
            idf = math.log(1.0 + (n_docs - df[qt] + 0.5) / (df[qt] + 0.5))
            freq = tf[qt]
            denom = freq + k1 * (1.0 - b + b * dl / avg_dl)
            score += idf * (freq * (k1 + 1.0)) / denom
        scored.append((score, row))

    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:top_k]


def query_catalog_domain(domain: str, query: str, top_k: int = 5) -> list[dict]:
    spec = CATALOG_DOMAINS[domain]
    rows = load_csv(CATALOG_DIR / spec["file"])
    expanded = expand_query(query)
    ranked = bm25_rank(expanded, rows, spec["fields"], top_k=top_k)
    results = []
    for score, row in ranked:
        if score <= 0:
            continue
        item = {"_score": round(score, 2)}
        for k in spec["summary"]:
            if k in row and row[k]:
                item[k] = row[k]
        results.append(item)
    return results


def synthesize(query: str, mode: str | None = None) -> dict:
    styles = load_csv(DATA_DIR / "styles.csv")
    palettes = load_csv(DATA_DIR / "palettes.csv")
    typographies = load_csv(DATA_DIR / "typography.csv")
    anti_slops = load_csv(DATA_DIR / "anti_slop.csv")

    if mode:
        m_low = mode.lower()
        filtered_styles = [s for s in styles if s.get("surface_mode", "").lower() == m_low]
        if filtered_styles:
            styles = filtered_styles

    top_styles = bm25_rank(query, styles, ["id", "name", "surface_mode", "category", "keywords", "composition"], top_k=3)
    best_style = top_styles[0][1] if top_styles else {}
    resolved_mode = mode or best_style.get("surface_mode", "Operate")

    style_id = best_style.get("id", "")
    pal_ranked = bm25_rank(f"{query} {style_id}", palettes, ["id", "style_id", "theme", "keywords"], top_k=3)
    exact_pals = [p for p in palettes if p.get("style_id") == style_id]
    if exact_pals and (not pal_ranked or pal_ranked[0][1].get("style_id") != style_id):
        q_low = query.lower()
        wants_dark = any(w in q_low for w in ("dark", "深色", "暗黑", "暗夜", "黑"))
        wants_light = any(w in q_low for w in ("light", "浅色", "亮面", "白底", "暖纸"))
        if wants_dark and pal_ranked and pal_ranked[0][1].get("theme") == "dark":
            best_palette = pal_ranked[0][1]
        elif wants_light and pal_ranked and pal_ranked[0][1].get("theme") == "light":
            best_palette = pal_ranked[0][1]
        else:
            best_palette = exact_pals[0]
    else:
        best_palette = pal_ranked[0][1] if pal_ranked else {}

    typo_pool = [t for t in typographies if t.get("surface_mode", "").lower() == resolved_mode.lower()] or typographies
    typo_ranked = bm25_rank(query, typo_pool, ["id", "surface_mode", "keywords", "notes"], top_k=2)
    best_typo = typo_ranked[0][1] if typo_ranked else {}

    slop_ranked = bm25_rank(
        f"{query} {resolved_mode} {best_style.get('category', '')}",
        anti_slops,
        ["surface_mode", "keywords", "slop_pattern"],
        top_k=5,
    )
    top_slops = [row for _, row in slop_ranked]

    # 从 592 条扩展素材库自动补充行业参考色板、UX 准则与设计系统/游戏引擎框架参考
    sys_query = f"{query} {'game ui engine middleware' if resolved_mode == 'Experience' else 'design system token'}"
    catalog_refs = {
        "industry_colors": query_catalog_domain("colors", query, top_k=2),
        "ux_rules": query_catalog_domain("ux", query, top_k=3),
        "chart_hints": query_catalog_domain("charts", query, top_k=2) if any(k in expand_query(query).lower() for k in ("dashboard", "chart", "analytics", "monitor", "fintech", "data")) else [],
        "design_systems": query_catalog_domain("systems", sys_query, top_k=2),
    }

    return {
        "query": query,
        "surface_mode": resolved_mode,
        "style": best_style,
        "alternatives": [row for _, row in top_styles[1:]],
        "palette": best_palette,
        "typography": best_typo,
        "anti_slop": top_slops,
        "catalog_refs": catalog_refs,
    }


def render_design_md(result: dict) -> str:
    st = result["style"]
    pal = result["palette"]
    ty = result["typography"]
    mode = result["surface_mode"]
    is_dark = pal.get("theme") == "dark"
    shadow_card = (
        "inset 0 1px 0 rgba(255, 255, 255, 0.07), 0 12px 32px -12px rgba(0, 0, 0, 0.45)"
        if is_dark
        else "0 1px 2px rgba(20, 21, 24, 0.05), 0 10px 28px -8px rgba(20, 21, 24, 0.08)"
    )

    slop_lines = "\n".join(
        f"- ❌ **{s['slop_pattern']}** → ✅ {s['replacement']}"
        for s in result["anti_slop"]
    )

    ux_refs = result.get("catalog_refs", {}).get("ux_rules", [])
    dont_key = "Don't"
    ux_block = "\n".join(
        f"- **[{u.get('Severity', 'Medium')}] {u.get('Issue', '')}**：✅ {u.get('Do', '')}（❌ {u.get(dont_key, '')}）"
        for u in ux_refs
    ) or "- 通用无障碍：保证 4.5:1 正文对比度、完整键盘焦点环与 reduced-motion 降级。"

    ind_colors = result.get("catalog_refs", {}).get("industry_colors", [])
    ind_block = "\n".join(
        f"- `{c.get('Product Type', '')}`：Primary `{c.get('Primary', '')}` / Bg `{c.get('Background', '')}` / Accent `{c.get('Accent', '')}` — {c.get('Notes', '')}"
        for c in ind_colors
    )

    ds_refs = result.get("catalog_refs", {}).get("design_systems", [])
    ds_block = "\n".join(
        f"- **{d.get('name', '')}**（{d.get('kind', '')} · {d.get('url', '')}）：{d.get('token_architecture', '')}"
        for d in ds_refs
    )

    return f"""# DESIGN.md · 项目设计系统单一真相源

> 由 `ui-polish/scripts/design_search.py` 基于查询 `{result['query']}` 生成（结合精选配方库与 613 条扩展素材库）。后续页面与组件必须严格对齐本文件 Token，禁止散落硬编码色值。

## 1. 场景模式与视觉方向

- **场景模式（Surface Mode）**：`{mode}`（`Operate/Read` 偏精密克制；`Persuade/Experience` 允许强比例反差与叙事张力）
- **选定风格**：`{st.get('id', '')}` — {st.get('name', '')}
- **构图原型**：{st.get('composition', '')}
- **表面与光影手法**：{st.get('surface_treatment', '')}
- **默认物理缓动**：`{st.get('motion_curve', '')}`
- **本风格红线**：{st.get('avoid', '')}

## 2. CSS Design Tokens（直接复制进 `:root`）

```css
:root {{
  /* 表面阶梯（带色相中性色，禁止纯黑 #000 / 纯白堆白） */
  --bg-canvas: {pal.get('bg_canvas', '#0b0d12')};
  --bg-surface: {pal.get('bg_surface', '#12151d')};
  --bg-elevated: {pal.get('bg_elevated', '#191e29')};
  --bg-inset: {pal.get('bg_inset', '#080a0e')};

  /* 文字与细描边 */
  --text-primary: {pal.get('text_primary', '#eef1f7')};
  --text-muted: {pal.get('text_muted', '#94a0b8')};
  --border-subtle: {pal.get('border', 'rgba(226,232,240,0.10)')};

  /* 唯一主强调色 + 语义状态色（禁止挪作装饰） */
  --accent: {pal.get('accent', '#4f8cff')};
  --accent-hover: {pal.get('accent_hover', '#6ea2ff')};
  --state-success: {pal.get('success', '#22c55e')};
  --state-warning: {pal.get('warning', '#f59e0b')};
  --state-danger: {pal.get('danger', '#ef4444')};
  /* 领域扩展语义槽（可选：当业务需独立第三色如“成本/配额/VIP”时启用，须与暖色告警拉开色相） */
  /* --accent-domain: #8c82f5; */

  /* 光影与字体 */
  --shadow-card: {shadow_card};
  --font-display: {ty.get('display_font', 'system-ui, sans-serif')};
  --font-body: {ty.get('body_font', 'system-ui, sans-serif')};
  --font-mono: {ty.get('mono_font', 'ui-monospace, monospace')};
}}
```

## 3. 排版与微细节规格

- **字号阶梯倍率**：`{ty.get('scale_ratio', '1.25')}`（≤6 级，正文 ≥14px）
- **大标题字距**：`{ty.get('title_tracking', '-0.025em')}` | **大写小标签字距**：`{ty.get('label_tracking', '+0.06em')}` | **正文行高**：`{ty.get('body_leading', '1.55')}`
- **排版要点**：{ty.get('notes', '')}
- **间距网格**：4pt/8pt 网格（`4/8/12/16/24/32/48/64`），嵌套圆角遵守「外圆角 = 内圆角 + 间距」。

## 4. 本场景反 AI 廉价味与行业 UX 准则

{slop_lines}

### 行业素材库命中 UX 建议
{ux_block}
{("\n### 行业色板参考（catalog/colors.csv）\n" + ind_block) if ind_block else ""}
{("\n### 设计系统 / 游戏 UI 框架参考（catalog/design-systems.csv）\n" + ds_block) if ds_block else ""}

## 5. 上线前必须跑通的确定性校验

```bash
python scripts/contrast_check.py --from-css <你的样式文件> --pair 正文 --text-primary --bg-surface --pair 辅助 --text-muted --bg-surface --apca
python scripts/ui_lint.py <你的样式或页面目录> --strict
python scripts/visual_capture.py --file <你的HTML> --out ./evidence --crops
```
"""


def export_spacing_tokens(system_id: str, fmt: str = "css") -> str | None:
    rows = load_csv(CATALOG_DIR / "spacing-systems.csv")
    row = next((r for r in rows if r.get("id") == system_id), None)
    if not row:
        return None
    raw = json.loads(row.get("css_vars_json", "{}") or "{}")
    header = f"/* {row['name']} ({row['url']}) — base: {row['base_unit']} */"
    if fmt == "tailwind":
        lines = [header, "@theme {"]
        for k, v in raw.items():
            lines.append(f"  {k}: {v};")
        lines.append("}")
        return "\n".join(lines)
    lines = [header, ":root {"]
    for k, v in raw.items():
        lines.append(f"  {k}: {v};")
    lines.append("}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="BM25 本地设计知识检索（精选配方 + 扩展行业/设计系统/间距/交互配方库）与 DESIGN.md 生成器")
    parser.add_argument("query", nargs="?", default="", help="产品类型、风格或气质关键词（中英文皆可）")
    parser.add_argument("--mode", choices=["Operate", "Read", "Persuade", "Experience"], help="限定场景模式")
    parser.add_argument("--domain", choices=list(CATALOG_DOMAINS.keys()), help="直接检索扩展行业素材库指定领域")
    parser.add_argument("--top", type=int, default=4, help="--domain 模式返回条数（默认 4）")
    parser.add_argument("--init-design-md", metavar="PATH", help="直接生成并写入持久化 DESIGN.md 文件")
    parser.add_argument("--export-tokens", metavar="SYSTEM_ID", help="导出大厂间距/断点令牌（如 apple-hig / material-design-3 / fluent-2 / ibm-carbon / atlassian-design / ant-design）")
    parser.add_argument("--format", choices=["css", "tailwind"], default="css", help="--export-tokens 输出格式（默认 css）")
    parser.add_argument("--json", action="store_true", help="以 JSON 格式输出检索结果")
    args = parser.parse_args()

    if args.export_tokens:
        out_tokens = export_spacing_tokens(args.export_tokens, fmt=args.format)
        if not out_tokens:
            rows = load_csv(CATALOG_DIR / "spacing-systems.csv")
            valid = ", ".join(r["id"] for r in rows if r.get("id"))
            print(f"未找到系统 `{args.export_tokens}`。可选值：{valid}", file=sys.stderr)
            return 2
        print(out_tokens)
        return 0

    if not args.query:
        parser.error("请提供查询关键词 query，或使用 --export-tokens <system-id>。")

    if args.domain:
        hits = query_catalog_domain(args.domain, args.query, top_k=args.top)
        if args.json:
            print(json.dumps({"domain": args.domain, "query": args.query, "hits": hits}, ensure_ascii=False, indent=2))
            return 0
        print(f"[行业素材库 · {args.domain}] 查询：{args.query}（命中 {len(hits)} 条）")
        if not hits:
            rows = load_csv(CATALOG_DIR / CATALOG_DOMAINS[args.domain]["file"])
            key_col = CATALOG_DOMAINS[args.domain]["summary"][0]
            sample_cats = sorted({r.get(key_col, "") for r in rows if r.get(key_col)})[:10]
            print(f"  未命中匹配项。可改用本领域常见主题词重试：{' / '.join(sample_cats)}")
            return 0
        for idx, item in enumerate(hits, 1):
            print(f"\n#{idx} (score={item.get('_score')})")
            for k, v in item.items():
                if k == "_score":
                    continue
                print(f"  {k}: {v}")
        return 0

    result = synthesize(args.query, mode=args.mode)
    if not result["style"]:
        print("设计知识库为空或缺失 data/styles.csv。", file=sys.stderr)
        return 2

    if args.init_design_md:
        out = Path(args.init_design_md)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render_design_md(result), encoding="utf-8")
        print(f"已生成持久化设计系统：{out}（模式：{result['surface_mode']}，风格：{result['style']['id']}，色板：{result['palette']['id']}）")
        return 0

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    st = result["style"]
    pal = result["palette"]
    ty = result["typography"]
    print(f"[场景模式] {result['surface_mode']}")
    print(f"[推荐风格] {st['id']} · {st['name']}")
    print(f"  构图原型：{st['composition']}")
    print(f"  表面手法：{st['surface_treatment']}")
    print(f"  物理缓动：{st['motion_curve']}")
    print(f"[推荐色板] {pal.get('id')} ({pal.get('theme')})")
    print(f"  canvas={pal.get('bg_canvas')}  surface={pal.get('bg_surface')}  elevated={pal.get('bg_elevated')}  accent={pal.get('accent')}")
    print(f"  text={pal.get('text_primary')}  muted={pal.get('text_muted')}  border={pal.get('border')}")
    print(f"[推荐字体] {ty.get('id')} (倍率 {ty.get('scale_ratio')}, 标题字距 {ty.get('title_tracking')}, 行高 {ty.get('body_leading')})")
    print(f"  要点：{ty.get('notes')}")
    print("[反廉价味必避]")
    for s in result["anti_slop"][:3]:
        print(f"  - {s['slop_pattern']} → {s['replacement']}")
    ind = result["catalog_refs"]["industry_colors"]
    if ind:
        print("[行业素材库参考色板 (194套)]")
        for c in ind:
            print(f"  - {c.get('Product Type')}: Primary={c.get('Primary')} Bg={c.get('Background')} Accent={c.get('Accent')}")
    ds = result["catalog_refs"].get("design_systems", [])
    if ds:
        print("[设计系统 / 游戏 UI 框架参考 (18套)]")
        for d in ds:
            print(f"  - {d.get('name')} ({d.get('url')}): {d.get('token_architecture')}")
    if result["alternatives"]:
        alts = "、".join(f"{a['id']}({a['name']})" for a in result["alternatives"])
        print(f"[备选风格] {alts}")
    print("\n提示：加 --init-design-md DESIGN.md 生成设计系统；加 --domain colors|styles|typography|charts|ux|landing|motion|systems|spacing|recipes 查全量扩展库；加 --export-tokens <id> 导出间距令牌。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
