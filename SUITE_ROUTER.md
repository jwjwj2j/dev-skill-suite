<!-- DEV_SKILL_SUITE:BEGIN -->
# 通用高级工程技能集 · 总控路由壳（≤60 行）

本工作区启用 `dev-skill-suite` 6 技能闭环。所有非琐碎工程任务先按表路由，再读对应技能的 `SKILL.md` 与 `Always Read` 文档；禁止跨界越权或跳过收口。

## Quick Routing（按场景唯一落点）

| 场景 / 用户意图 | 激活技能 | 核心交付物 |
|---|---|---|
| 新需求立项、需求模糊、方案/架构评审 | `spec-forge` | 规格卡 `spec.md`（含验收标准与否决方案） |
| 报错、白屏、功能异常、状态错乱 | `bug-hunter` | 最小复现 + 根因证据 + 红→绿回归用例 |
| 卡顿、掉帧、慢查询、内存涨、构建慢 | `perf-doctor` | 去节流基线 + 热点证据 + A/B 量化对比 |
| 审别人 PR、解耦重构、清技术债 | `code-craft` | 复杂度扫描 + 行为等价小步重构 / 评审意见 |
| 界面丑、没高级感、配色/排版/HUD 打磨 | `ui-polish` | 视觉配方 + 对比度/静态扫描 + 前后对比与 A–F 评分 |
| 代码写完准备说「完成 / 提交 / 交付」 | `jiu-jiu-wei-gong` | `audit-report.md`（六节 + 门禁退出码 + 附录结论表） |

## 典型串联流水线（接缝不漏检）

- **新功能 / 新页面**：`spec-forge` → 实现 →（有界面走 `ui-polish`）→ `jiu-jiu-wei-gong`（拿 `spec.md` 强审）
- **修 Bug**：`bug-hunter` → `jiu-jiu-wei-gong`（快档或标准单审验证无回归与接缝）
- **做性能优化**：`perf-doctor` → `jiu-jiu-wei-gong`（重点查第 6 问边界与第 9 问近似冒充精确）
- **做重构**：`code-craft` → `jiu-jiu-wei-gong`（重点查第 2 问未接线与第 4 问错误吞掉）

## 边界铁律（冲突裁决）

- `ui-polish` **只动视觉层**；发现逻辑 bug 转 `bug-hunter`，发现掉帧转 `perf-doctor`（禁降画质抵性能债）。
- `code-craft` **重构不混新需求**；只做行为等价变换，先有测试锁行为。
- `jiu-jiu-wei-gong` **不管重构口味**，只判「承诺 vs 实现」会不会错；任何代码改动交付前必过此闸门。

## Red Flags — STOP

- 「需求很清楚，直接写吧」→ 跨文件/多状态先过 `spec-forge` 钉尺子。
- 「猜一下改两行试试」→ 停，回 `bug-hunter` 先拿最小复现。
- 「肉眼看着变快了 / 变好看了」→ 停，跑对应定量脚本与对比证据。
- 「测试绿了，搞定！」→ 停，进 `jiu-jiu-wei-gong` 跑范围脚本与收口表。
<!-- DEV_SKILL_SUITE:END -->
