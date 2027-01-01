---
name: jiu-jiu-wei-gong
display_name: "久久为功"
description: >
  代码写完、宣布完成前的自审（v2 · 全套件收口总闸门），专找偷工减料：少写的分支、漏接的调用、被简化代码顶掉的复杂逻辑（复杂度守恒被违反处）与跨技能接缝漏网。
  当用户说「检查有没有漏」「是不是写少了」「再核一遍」「自审」「别糊弄」「还有没有没覆盖的」「这算写完了吗」「帮我把关」时必须使用；
  每个非琐碎编码任务的收尾、提交前、合并前、交付前，在说「完成 / 搞定 / 测试都过了」之前也要主动激活，即使没有明说自审。
  不适用：纯问答、纯检索、纯方案/架构评审（归 spec-forge）、只读解释、只改格式/注释/依赖版本；别人的 PR 做整体审查/重构口味用 code-craft（code-review），只查漏写、漏接、简化仍用本技能。
  改一行、改注释、调格式、升依赖这类小改动走快档，不必拉全套。
---

# 久久为功（v2）

功效在收尾。代码跑通不等于写完：写通的那条路径之外，还有没写的分支、没接的调用、没兜的错误，以及不同任务交接处漏掉的接缝。

**复杂度守恒**：需求的复杂度不会因为代码写得简单而消失，它被推到没写的分支、没接的调用、没兜的错误上。每一处「这里简单了」，都要能回答「那部分复杂度由谁承担」。

**权衡**：偏多审一遍，不偏向快交付。档位按规则判，不按赶时间的心情判。六节是顺序，不是菜单；检验是闸门，没过不许进下一节。

## Always Read

1. `references/protocol.md` —— 六节全文、档位、跨技能接缝审查、五行、报告骨架。**默认读全文；快档按 Common Tasks 指定段落读。只读 `SKILL.md` 不读它，等于没开始。**
2. `references/ten-questions.md` —— 第三步逐条判之前读，不要凭十个标题审。
3. `references/report-template.md` —— 第六步输出前读。

`references/anti-patterns.md` 拿不准时查；`references/gotchas.md` 踩到同类时查；`scripts/audit_scope.py` 第二步跑；`scripts/run_gates.py` 第六步跑。

## Common Tasks

| 任务 | 读什么 | 走什么 |
|---|---|---|
| 非琐碎代码收尾 / 自审（默认） | `protocol.md` + `ten-questions.md` + `report-template.md` | 六节全套（按体量/风险定单审或双审） |
| 快档：单文件、<20 行、无新控制流、非高风险面 | `protocol.md` § 二/三 + `ten-questions.md` 第 1、2、5 问 | 快档；命中即升档进第四节 |
| 跨技能收口（接在 `ui-polish`/`perf-doctor`/`code-craft` 后） | `protocol.md` § 三 接缝审查 + 对应重点问 | 查交互钩子、边界/精度退化、漏接线 |
| 只审查不改（别人的仓 / 只读 / 没授权） | `protocol.md` § 一–五、六 | 第五步只出修法，不 commit |
| 多子任务 / 长跑（≥3 个独立子任务） | `protocol.md` + 本技能 | 主 Agent 兼 review，worker 产物不能直接当完成 |
| 纯问答 / 检索 / 方案评审 / 格式化 / 注释 / 依赖版本 | 不激活 | 方案评审转 `spec-forge`，重构评审转 `code-craft` |

## 本轮锚点

- **Goal** —— 拿什么当承诺的尺子：优先 `spec-forge` 产出的 `spec.md` / 需求原文 / issue（第一节）。
- **Boundaries** —— 哪些单元在审、哪些明确不碰；单审还是双审（第二节）。
- **Done When** —— 六节检验全过 + `scripts/run_gates.py` 验证块 + 附录单元结论表已贴（第六节）。

## Session Discipline

每个新任务重读 `SKILL.md` 和 `references/protocol.md`，重新匹配、重新定档。上下文会压缩，凭记忆等于没读。

## Known Gotchas

- 暂停 / 恢复只停循环、不清输入或瞬态 → 恢复后沿用旧状态。见 `references/gotchas.md#1`。
- 重置 / 重开不清震屏、闪白、顿帧等瞬态 → 新一局继承上一局。见 `#2`。
- 初始化坐标 / 状态被下一帧逻辑覆盖 → 预警位置和实体位置不一致。见 `#3`。
- 性能数字先排除测量环境节流（窗口遮挡、后台标签、rAF 降频），再谈优化。见 `#4`。

## Core Principles

**基准先行**：优先认领 `spec.md` / 需求原文做强审；无原文为弱审，盲区句必须进报告第一行。

**复杂度守恒**：每处「这里简单了」都要能回答「那部分复杂度由谁承担」。

**证据化**：每条命中五行齐全；「不成立」须具名保护者；达双审门槛而无子 Agent 时，报告第一行写「双审未开」。

**修复带用例**：先红后绿；单元用例只证明函数，集成用例才证明接线。

**收口闭环**：六节齐全 + `run_gates.py` 实测退出码 + 附录单元结论表；真实新坑按 2/3 门槛回流对应技能 `gotchas.md`。

## Red Flags — STOP

- 「这次改动很小，不用全套」→ 先跑 `scripts/audit_scope.py`（支持 `.audit-scope.json`）再定档。
- 「测试 / 构建都过了」→ 影子绿不等于需求绿（第 10 问）；且必须贴 `run_gates.py` 实测结果。
- 「这个输入不可能出现」→ 写不出具名保护者就是隐患。
- 「报告先不写，代码改完就行」→ 没有单元结论表，「全跑过了」无法证伪。

## 文件

- `references/protocol.md` / `ten-questions.md` / `anti-patterns.md` / `gotchas.md` / `report-template.md`
- `scripts/audit_scope.py`（支持 `.audit-scope.json`）/ `scripts/run_gates.py` / `scripts/smoke_test.py` / `scripts/session_start.py` / `scripts/install_global_shell.py`
