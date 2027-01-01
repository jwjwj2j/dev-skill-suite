---
name: code-craft
display_name: "代码审查与安全重构"
description: >
  PR 整体代码审查、结构解耦、安全等价重构与外部评审意见核实技能：专注可维护性、职责边界、抽象层级与技术债清理，并内置反盲从评审接收协议。
  当用户说「帮我 review 这段代码」「审一下这个 PR」「重构一下」「代码太乱了」「拆一下模块」「清一下技术债」「别人提了这些 review 意见帮我看看」时必须使用。
  不适用：交付前查自己漏写分支/漏接调用/复杂度守恒（归 jiu-jiu-wei-gong）、纯功能 bug 排障（归 bug-hunter）、纯性能优化（归 perf-doctor）、纯视觉打磨（归 ui-polish）或新需求立项（归 spec-forge）。
---

# 代码审查与安全重构（code-craft）

`jiu-jiu-wei-gong` 管的是「会不会错」，`code-craft` 管的是「好不好改、清不清楚、怎么安全拆而不改坏」。

**权衡**：重构以**行为等价**为铁律，以**降低真实变更成本**为目的——绝不为了“看着更优雅”把稳定代码推倒重来，也不在重构 diff 里夹带新需求。

## Always Read

1. `references/protocol.md` —— 三大工作模式（PR 整体评审 / 安全等价重构 / 反盲从评审接收协议）。**每次激活先读。**
2. `references/review-template.md` —— 输出评审或重构报告前读。

`references/anti-patterns.md` 拿不准过度设计或评审尺度时查；`scripts/complexity_scan.py` 评审与重构前必跑。

## Common Tasks

| 任务 | 读什么 | 走什么 |
|---|---|---|
| 审别人 PR / 存量代码整体审查（只读） | `protocol.md` § 一 + `review-template.md` | 跑 `complexity_scan.py` → 按 P0/P1/P2 分级出具体改法，不动代码 |
| 安全等价重构（解耦 / 拆巨型函数 / 去重） | `protocol.md` § 二 + `anti-patterns.md` | 跑 `complexity_scan.py` → 先锁行为测试 → 小步等价变换 → 交 `jiu-jiu-wei-gong` 验接线 |
| 处理别人 / 另一 Agent 提的 Review 意见 | `protocol.md` § 三（反盲从接收协议） | 逐条回代码核实技术事实 → 成立再改，误判拿证据反驳 |
| 交付前自查漏写 / 修 Bug / 性能优化 / 美化 | 不激活 | 转 `jiu-jiu-wei-gong` / `bug-hunter` / `perf-doctor` / `ui-polish` |

## 本轮锚点

- **Goal** —— 本轮是只读评审、安全重构还是处理外部意见；要降低哪一处具体的变更痛点。
- **Boundaries** —— **重构绝不混入新功能或顺手改行为**；只读评审绝不擅自改他人代码。
- **Done When** —— `scripts/complexity_scan.py` 量化前后对比（重构时）+ 行为测试全绿 + 交 `jiu-jiu-wei-gong` 核验第 2/4 问（未接线/错误吞掉）。

## Session Discipline

每个新任务重读 `SKILL.md` 与 `references/protocol.md`，先用 `complexity_scan.py` 拿真实复杂度热点，不凭主观口味拍脑袋。

## Core Principles

**数据指路再动刀**：先跑 `scripts/complexity_scan.py` 找出真正超长函数、深层嵌套和高分支热点，不对健康小函数瞎折腾。

**无锁不重构**：动刀前必须有覆盖现有行为的测试（或先补特征测试 Characterization Test）；没有行为锁，重构等于盲拆。

**小步等价、功能分离**：每次重构提交只做一类结构变换（提函数/拆模块/收口重复），每步跑绿，禁止在重构里夹带需求变更。

**反盲从接收（Anti-Sycophancy）**：收到外部 Review 意见先回源码验证前提真伪；禁止未经查证就表演式回复“您说得对，马上全改”。

**克制抽象（Rule of Three）**：两处相似优先容忍，三处同因同变再抽象；拒绝提前为假想需求造三层工厂/接口。

## Red Flags — STOP

- 「重构顺便把这个新需求/小 bug 也一起改了吧」→ 停，行为变化与结构变化必须分拆。
- 「这段没测试，但我很小心不会改坏」→ 停，先补行为特征测试再拆。
- 「审稿人说这里要改成策略模式，我马上照改」→ 停，走反盲从接收协议先核实是否过度设计。
- 「建议优化一下这里的可读性」→ 评审禁说空话；必须给具体痛点、位置和可执行改法。

## 文件

- `references/protocol.md` / `review-template.md` / `anti-patterns.md` / `gotchas.md`
- `scripts/complexity_scan.py` / `scripts/smoke_test.py`
