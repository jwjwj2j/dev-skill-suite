---
name: bug-hunter
display_name: "证据驱动根因排障"
description: >
  功能 bug、运行时报错、白屏、状态错乱、测试或构建失败的系统化根因排障技能；强制先最小复现、二分取证、再最小修复与回归锁定，并带三击架构熔断。
  当用户说「修一下这个 bug」「报错了」「白屏了」「为什么不生效」「测试挂了」「构建失败」「状态乱了」「排查一下原因」时必须使用。
  不适用：纯视觉丑/排版配色打磨（归 ui-polish）、纯卡顿/慢/内存优化（归 perf-doctor）、新需求方案设计（归 spec-forge）、代码整体重构（归 code-craft）；
  修完非琐碎代码后，交 jiu-jiu-wei-gong 做交付前回归与接缝自审。
---

# 证据驱动根因排障（bug-hunter）

猜一个改一行试试，是把小 bug 放大成系统灾难的最快方式。排障不是碰运气，是**先稳定复现红灯 → 拿证据二分缩小范围 → 分清现象/诱因/根因 → 单点最小修复 → 先红后绿锁定**。

**权衡**：宁可多花 3 分钟打日志/二分拿铁证，也不允许“加个 `if (x)` / `try-catch` 把报错压下去”。

## Always Read

1. `references/protocol.md` —— 五步排障闸门、三击架构熔断与环境污染排查清单。**每次激活先读。**
2. `references/triage-template.md` —— 输出排障记录或复杂 bug 交接前读。

`references/anti-patterns.md` 拿不准是不是在掩盖症状时查；`references/gotchas.md` 踩同类坑时查；`scripts/triage_check.py` 收口必跑。

## Common Tasks

| 任务 | 读什么 | 走什么 |
|---|---|---|
| 功能 bug / 运行时报错 / 测试失败（默认） | `protocol.md` + `triage-template.md` | 最小复现 → 二分取证 → 根因修复+红绿用例 → 同类扫描 |
| 偶发 / 并发 / 环境相关诡异故障 | `protocol.md` § 一/二 + `anti-patterns.md` | 先排缓存/端口/构建旧产物/时间与并发，再锁最小复现 |
| 连续修 2 次仍未解决的顽固 bug | `protocol.md` § 三（三击熔断） | 停手停补丁，回退重审状态模型与架构假设 |
| 纯视觉丑 / 卡顿慢 / 新需求 / 重构 | 不激活 | 转 `ui-polish` / `perf-doctor` / `spec-forge` / `code-craft` |

## 本轮锚点

- **Goal** —— 具体哪条路径报错/异常、期望行为与实际行为的精确差异。
- **Boundaries** —— 只修本 bug 根因，**不顺手重构无关代码**（结构欠账记下来交 `code-craft`）。
- **Done When** —— 有可复现的红→绿回归用例 + 全仓扫过同类模式 + `scripts/triage_check.py` 通过 + 交 `jiu-jiu-wei-gong` 验无回归。

## Session Discipline

每个新故障重读 `SKILL.md` 与 `references/protocol.md`；绝不拿上一个 bug 的经验直接套因。

## Core Principles

**无复现不猜因**：没有稳定触发失败的最小命令/步骤/用例前，禁止修改业务代码。

**单变量二分**：每次只验证一个假设；严禁一次同时改 3 个文件“看看能不能好”。

**治根不压症**：分清「现象（报错行）」「诱因（触发输入）」「根因（错误不变式）」；套 `?.` / `try {} catch {}` 压住报错属于掩盖罪证。

**三击熔断（3-Strike Escalation）**：针对同一故障连续 3 次尝试修复仍未通过复现验证时，**强制停手禁止第 4 次打补丁**，退回质疑架构/状态流/环境前提并向用户汇报证据。

**同类全仓扫净**：修完当前点后，按同一根因模式全仓检索，防止同款 bug 潜伏在隔壁文件。

## Red Flags — STOP

- 「大概是这里空值了，先加个 `if (!x) return` 试试」→ 停，先查 `x` 为什么变成空。
- 「复现不了，但我看代码感觉改这里能好」→ 停，无复现的修复无法证伪。
- 「已经改了 3 轮还是挂，我再加个补丁试试」→ 触发三击熔断！停手重审根假设。
- 「修完手动点了下好了，单测不用补」→ 没有先红后绿的回归用例，下周必定复发。

## 文件

- `references/protocol.md` / `triage-template.md` / `anti-patterns.md` / `gotchas.md`
- `scripts/triage_check.py` / `scripts/smoke_test.py`
