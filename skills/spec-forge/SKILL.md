---
name: spec-forge
display_name: "规格锚定与方案评审"
description: >
  需求立项、模糊想法拆解与架构/方案评审技能：写第一行代码前把承诺钉成可证伪的规格卡（spec.md）与微粒度实施计划，直接为下游 jiu-jiu-wei-gong 提供强审基准。
  当用户说「帮我设计一下」「先出个方案」「方案评审」「架构评审」「需求梳理」「拆解任务」「从零做一个新功能/新项目」时必须使用；
  跨模块开发（预估 >3 文件）、引入新状态机/数据模型或需求边界模糊时也要主动激活。
  不适用：单文件小修小补、纯功能排障（归 bug-hunter）、纯视觉美化（归 ui-polish）、已写完代码的正确性自审（归 jiu-jiu-wei-gong）或 PR 代码品味审查（归 code-craft）。
---

# 规格锚定与方案评审（spec-forge）

开工前 10 分钟钉死尺子，省掉收尾 10 小时返工。需求写得越模糊，实现时偷工减料和理解跑偏的缝隙就越大；没有需求原文，下游 `jiu-jiu-wei-gong` 就只能跑「弱审」。

**权衡**：宁可先追问 2–3 个硬问题把边界问清，也不凭空脑补写一份看似完整却方向跑偏的大方案。

## Always Read

1. `references/protocol.md` —— 五步闭环（苏格拉底澄清 → 方案取舍 → 双段 `spec.md` → `spec_lint.py` → 交接）。**每次激活先读。**
2. `references/spec-template.md` —— 输出 `spec.md` 前必读。

`references/anti-patterns.md` 审方案拿不准时查；`references/gotchas.md` 踩同类坑时查；`scripts/spec_lint.py` 收口必跑。

## Common Tasks

| 任务 | 读什么 | 走什么 |
|---|---|---|
| 新功能 / 新项目立项（默认） | `protocol.md` + `spec-template.md` | 最多 3 问澄清 → 方案对比 → 双段 `spec.md` → `spec_lint.py` |
| 已有方案 / 架构评审（只评不写码） | `protocol.md` § 二/三 + `references/anti-patterns.md` | 核对缺口、隐藏假设与失败模式，输出评审结论 |
| 大需求切片拆解（≥3 独立子任务） | `protocol.md` § 四 + `spec-template.md` | 拆成可独立验证的微粒度步与接口契约 |
| 排障 / 美化 / 审已有代码 | 不激活 | 转 `bug-hunter` / `ui-polish` / `code-craft` / `jiu-jiu-wei-gong` |

## 本轮锚点

- **Goal** —— 要解决什么真实问题、用户原话里的硬约束是什么。
- **Boundaries** —— 只产出决策、规格卡与实施计划，**未经确认不写业务实现代码**。
- **Done When** —— `spec.md` 通过 `scripts/spec_lint.py`（0 ERROR）+ 关键决策获用户确认。

## Session Discipline

每个新立项重读 `SKILL.md` 与 `references/protocol.md`；绝不拿上一轮需求假设套下一轮。

## Core Principles

**先问后写（最多 3 问）**：需求有歧义时，用 2–3 个直击边界的多选/是非题澄清（附推荐项），禁止一口气问 10 个废话问题，也禁止替用户拍板核心取舍。

**无备选不叫方案**：每个重要技术决策必须列出至少 1 个**被否决的备选方案**及具体否决理由，防止路径依赖。

**显式写 Non-Goals**：不写「本轮明确不做」的规格必然范围蔓延；写清 Non-Goals 才能让下游 `jiu-jiu-wei-gong` 区分「按需求不做」与「漏写」。

**可证伪验收标准**：每条验收标准必须可测（输入/动作 → 可观察结果），禁用「尽量快 / 适当优化 / 合理处理」等空话（跑 `scripts/spec_lint.py` 机械拦截）。

**微粒度实施步**：下半段计划必须落到精确文件路径、变更接口与每步验证命令，拿到即可执行或派发子 Agent。

## Red Flags — STOP

- 「需求挺简单的，不用写规格直接开写吧」→ 跨模块/新状态机没有尺子，下游必掉弱审。
- 「先把所有细节都假设好，省得问用户」→ 关键边界猜错一次，返工成本是提问的 20 倍。
- 「验收标准写『功能正常、体验流畅』就行」→ 空话无法证伪；跑 `scripts/spec_lint.py`。
- 「只有一个方案，不用写备选」→ 没对比过的方案往往藏着过度设计或隐含死胡同。

## 文件

- `references/protocol.md` / `spec-template.md` / `anti-patterns.md` / `gotchas.md`
- `scripts/spec_lint.py` / `scripts/smoke_test.py`
