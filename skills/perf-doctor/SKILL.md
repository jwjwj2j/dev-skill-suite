---
name: perf-doctor
display_name: "量化性能优化"
description: >
  软件与游戏的量化性能优化技能：强制先排除环境测量污染（节流/冷启动/缓存）、再建同环境基线、Profile 找真热点、单变量改动并用统计脚本做 A/B 验收，严禁降画质或牺牲精度抵性能债。
  当用户说「太卡了」「掉帧」「加载慢」「响应慢」「接口慢」「内存泄漏」「内存涨得厉害」「构建太慢」「优化性能」时必须使用。
  不适用：纯界面美化（归 ui-polish）、纯功能逻辑报错（归 bug-hunter）、纯代码风格重构（归 code-craft）；
  优化改动完成后，必须交 jiu-jiu-wei-gong 重点核验第 3 问（缓存失效）、第 6 问（边界）与第 9 问（近似冒充精确）。
---

# 量化性能优化（perf-doctor）

没有测量就没有优化；没有干净环境就没有测量。大量“性能优化”其实是**对着节流假象开药方**，或者**靠砍画质/砍精度伪造提速**。

**权衡**：先证伪环境污染，再拿 Profiler 锁定占总耗时 ≥20% 的真热点；宁可不做微优化，绝不以清晰度、正确性或缓存一致性为代价换数字。

## Always Read

1. `references/protocol.md` —— 五步量化优化闭环、环境污染排查清单与防抵债铁律。**每次激活先读。**
2. `references/perf-template.md` —— 输出 `perf-report.md` 前必读。

`references/anti-patterns.md` 拿不准是不是伪优化时查；`references/gotchas.md` 查已实测的测量陷阱；`scripts/bench_compare.py` A/B 验收必跑。

## Common Tasks

| 任务 | 读什么 | 走什么 |
|---|---|---|
| 帧率 / 渲染卡顿（Web / Canvas / 3D / 游戏） | `protocol.md` + `gotchas.md` + `perf-template.md` | 先排窗口/rAF 节流 → 采帧时基线 → Profile → 单变量优化 → `bench_compare.py` |
| 接口延迟 / 算法慢 / 大数据卡死 | `protocol.md` + `anti-patterns.md` | 建同数据量基线 → 找真实热点 → 算法/批处理/索引优化 → A/B 对比 |
| 内存持续上涨 / GC 抖动 | `protocol.md` § 二/三 | 多轮操作前后快照对比 → 定位泄漏引用链（监听/缓存/纹理未释放） |
| 纯视觉丑 / 功能报错 / 风格重构 | 不激活 | 转 `ui-polish` / `bug-hunter` / `code-craft` |

## 本轮锚点

- **Goal** —— 哪个具体指标慢/卡（FPS、P95 延迟、首屏耗时、堆内存、构建秒数）及目标值。
- **Boundaries** —— 不降低画质/DPR、不改坏业务精确度、不破坏外部契约。
- **Done When** —— 同环境前后 ≥5 轮采样 + `scripts/bench_compare.py` 原始输出 + 交 `jiu-jiu-wei-gong` 核验第 3/6/9 问。

## Session Discipline

每次性能排查重读 `SKILL.md` 与 `references/protocol.md`；绝不拿不同硬件、不同窗口状态或不同数据量的数字做跨环境对比。

## Known Gotchas

- 浏览器窗口遮挡、标签后台或失焦时 rAF 会被压到 1–15 fps，误导开发者降 DPR 毁画质。见 `references/gotchas.md#1`。

## Core Principles

**先排污染再测数**：窗口置顶、排除后台节流、预热冷启动（Warmup）、固定数据规模与构建模式（测生产包不测 dev 热更包）。

**热点驱动不盲猜**：没有 Profiler/计时拆解数据证明某段代码占主要耗时，禁止凭直觉“顺手优化一下”。

**单变量 A/B + 统计说话**：每次只改一个变量，前后各采 ≥5 组样本跑 `scripts/bench_compare.py`，高抖动（CV > 15%）必须重测，禁止“体感变快了”。

**禁以画质/正确性抵债**：禁止通过降 DPR、降分辨率、删必要校验或用近似算法冒充精确来刷高帧率或缩短耗时。

## Red Flags — STOP

- 「帧率只有 10fps，我把 DPR 降到 1 吧」→ 停，先查窗口是否失焦/遮挡（`gotchas.md#1`），且禁止用变糊抵债。
- 「我觉得这里循环挺慢的，先改写一下」→ 停，无基线与热点计时不准动代码。
- 「改动前测了 1 次 800ms，改完测了 1 次 400ms，提速 50%！」→ 单次采样可能是冷热缓存差异；跑预热 + ≥5 轮 + `bench_compare.py`。
- 「加了内存缓存快了十倍」→ 停，缓存有没有容量上限与失效路径？收口必交 `jiu-jiu-wei-gong` 查第 3、8 问。

## 文件

- `references/protocol.md` / `perf-template.md` / `anti-patterns.md` / `gotchas.md`
- `scripts/bench_compare.py` / `scripts/smoke_test.py`
