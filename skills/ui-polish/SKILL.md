---
name: ui-polish
display_name: "界面美学打磨"
description: >
  产品界面美学打磨（v2.7 · 融合 BM25 设计知识检索、DESIGN.md 真相源、组件设计规则与 5 步动词精修流）：把软件和游戏的 UI 从「能用/廉价/AI 模板脸」打磨到高定、有辨识度的专业水准。
  当用户说「界面丑」「把 UI 做好看」「美化 / 打磨界面」「UI 没有高级感」「配色 / 排版 / 字体优化」「游戏 HUD / 菜单 / 结算页好看一点」「这页面看着廉价」时必须使用；
  新建软件页面、游戏界面、落地页且对视觉品质有要求时也使用。覆盖网页 / 桌面软件界面与游戏 HUD、菜单、反馈特效。
  不适用：纯功能 bug（归 bug-hunter）、纯性能优化（归 perf-doctor）、无视觉变化的逻辑改动（正确性自审归 jiu-jiu-wei-gong）；
  海报、Logo、品牌 VI、插画等平面创作归对应设计技能，本技能只管产品界面本身。
---

# 界面美学打磨（v2.7）

好看不是靠模型临场猜渐变。好看是**场景模式精准定位 + 数据驱动设计系统（`DESIGN.md`）+ 动词化外科手术精修 + 像素与脚本举证**。

**权衡**：先按场景分清克制还是张力（`Operate/Read` 求精密克制，`Persuade/Experience` 求视觉张力），再先减噪后加质感；宁可克制有辨识度，绝不落 AI 模板脸。

## Always Read

1. `references/design-core.md` —— 通用原则、4 场景模式与 5 步动词工作流（`distill → critique → normalize → polish → audit`）。**每次激活先读。**
2. `references/art-direction.md` —— 高定视觉配方、1:3 张力法则与 AI 廉价味清剿清单。**写样式前先跑 `scripts/design_search.py` 生成或对齐 `DESIGN.md`。**

## Common Tasks

| 任务 | 读什么 | 走什么 |
|---|---|---|
| 从零新建高定界面 | `design-core.md` + `art-direction.md` + 对应领域手册 | 先跑 `design_search.py --init-design-md DESIGN.md` → 按 Token 构建 → `audit` |
| 软件 UI 打磨（网页 / 桌面 / 后台 / 表单） | `design-core.md` + `art-direction.md` + `references/software-ui.md` | 现状扫描 → 定模式/`DESIGN.md` → `distill→normalize→polish→audit` |
| 游戏 UI 打磨（HUD / 菜单 / 结算 / 反馈） | `design-core.md` + `art-direction.md` + `references/game-ui.md` | 同上；`Experience` 模式，战斗可读性第一铁律 |
| 对齐主流设计系统 / 游戏 UI 引擎（M3 / HIG / Fluent / Ant / Carbon / Atlassian / Polaris / shadcn / Mantine / Tailwind / Noesis / Gameface / Unity / UMG / Godot） | `references/design-systems.md` | 跑 `design_search.py "<关键词>" --domain systems\|spacing` 查分层/断点/间距，`--export-tokens <id>` 导令牌 |
| 复用开源交互组件配方（液态玻璃 / Keyframery 99 组件+12 手势 / 拖拽堆叠 / 3D 倾角卡 / 液态金属 / 实时预览 / Agent 审批） | `references/treasure-atlas.md` | 跑 `design_search.py "<关键词>" --domain recipes` 拿依赖包、Props、AI 提示词与无障碍兜底 |
| 编写或评审具体组件（Button / 表单 / 浮层弹窗 / 导航 / 反馈 / 图表表格 / 跨端系统组件） | `references/component-rules.md` | 按组件族核对尺寸、动效、ARIA/RM/RTL 契约与实抓红线禁区 |
| 精准局部手术（`distill` 减噪 / `critique` 批判 / `normalize` 归一 / `polish` 精修） | `design-core.md` § 九 + `references/review-report.md` | 只执行指定动词动作，不乱扩 scope |
| 只评审不改（给意见 / A–F 打分） | `design-core.md` + `art-direction.md` + `references/review-report.md` | 跑 `ui_lint.py` + `contrast_check.py`，出 A–F 评分报告 |
| 纯功能 bug / 性能 / 代码正确性 | 不激活 | 分别转 `bug-hunter` / `perf-doctor` / `jiu-jiu-wei-gong` |

## 本轮锚点

- **Goal** —— 哪个界面、场景模式（`Operate/Read/Persuade/Experience`）、选定的 `DESIGN.md` 配方与用户审美痛点。
- **Boundaries** —— 只动视觉层，不动业务逻辑；触及 DOM/类名/重置流程后，交 `jiu-jiu-wei-gong` 快档验接线。
- **Done When** —— `DESIGN.md` 已对齐 + `ui_lint.py` & `contrast_check.py` 贴输出 + 前后对比与局部裁切（无环境须显式声明降级）+ A–F 最低维 ≥4。

## Session Discipline

每个新任务重读 `SKILL.md` 和 Common Tasks 对应文件，先查项目是否已有 `DESIGN.md`；无则跑 `design_search.py` 定调，凭记忆等于没读。

## Known Gotchas

- 硬边径向渐变一眼廉价 → 末端到透明 + 多层软边叠加。见 `references/gotchas.md#1`。
- 降分辨率 / 降 DPR 不是美化 → 帧率问题转 `perf-doctor`。见 `references/gotchas.md#2`。
- 静态采集缺 `/favicon.ico` 204 兜底或 Node 缺 Playwright → 优先用 `scripts/visual_capture.py`。见 `#3`。
- 响应式 Grid 单项 `grid-column: 1 / -1` 未固定兄弟行会导致掉行孤立 → 显式声明行列。见 `#4`。
- `prefers-reduced-motion` 写 `transition: none` 会吞掉 `transitionend` 卡死弹层卸载 → 改 `0.01ms !important`。见 `#5`。
- Tailwind v4 `outline-none` 毁 `forced-colors`、RTL Portal 须显式 `dir="rtl"`、无头原语语义/事件坑 → 见 `#6`、`#7`。

## Core Principles

**数据定调不盲猜**：动手前跑 `scripts/design_search.py` 检索 `data/*.csv` 并落盘 `DESIGN.md`（若项目已有 Token 则对齐之），消灭跨页漂移。

**模式定野心**：`Operate / Read`（后台/工具/文档）追求精密与低认知负荷；`Persuade / Experience`（落地页/游戏）敢给大比例反差与主视觉焦点。

**五步动词外科手术**：按 `distill`（减噪）→ `critique`（诊断）→ `normalize`（归一 Token）→ `polish`（质感微交互）→ `audit`（脚本+裁切+A–F）推进，不搞一锅炖。

**数字与像素举证**：`ui_lint.py` 扫廉价味、`contrast_check.py` 验对比度（支持 `--from-css`/`--under`/`--apca`）、`visual_capture.py`（优先 Python Playwright + 自动探测本机 Chrome/Edge，兜底 `visual_capture.mjs`）留前后图、溢出检测与 100% 裁切证据。

## Red Flags — STOP

- 「直接手写几套色值和渐变吧，不用查库/建 DESIGN.md」→ 停，先跑 `design_search.py` 锁定设计系统。
- 「后台工具页搞成炫酷霓虹渐变，或把落地页做成平庸表单」→ 场景模式错位；回 `design-core.md` § 一。
- 「套个居中卡片 + 紫蓝渐变按钮」→ AI 模板脸；回 `art-direction.md` 与 `data/anti_slop.csv`。
- 「对比度/间距肉眼看着差不多」→ 跑 `contrast_check.py` 和 `ui_lint.py`，数字说话。
- 「跳过截图对比直接说变好看了」→ 无法证伪；必须留对比图或诚实标「待实机视觉验收」。

## 文件

- `references/design-core.md` / `art-direction.md` / `software-ui.md` / `game-ui.md` / `design-systems.md` / `treasure-atlas.md` / `component-rules.md` / `review-report.md` / `gotchas.md`
- `data/styles.csv` / `palettes.csv` / `typography.csv` / `anti_slop.csv` + `data/catalog/`（14 张 CSV 共 686 条：68 条本地精选 + 577 条 MIT 行业素材 + 18 套设计系统/游戏 UI 框架 + 6 大厂间距/断点规范 + 17 套开源交互与工程配方）。
- `scripts/design_search.py`（支持 `--domain` 含 `systems`/`spacing`/`recipes`、`--export-tokens` 与 `--init-design-md`）/ `contrast_check.py` / `ui_lint.py` / `visual_capture.py` / `visual_capture.mjs` / `smoke_test.py`
