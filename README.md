# Pro Dev Skill Suite · 通用高级工程技能集（v2.7）

一套**独立、可移植、零项目耦合**的软件与游戏全生命周期 Agent 技能集，以 `ui-polish` 和 `jiu-jiu-wei-gong` 的高标准工程范式为母本，融合开源标杆（`UI UX Pro Max` 577 条 MIT 素材库、`Impeccable` 场景模式与工艺底线、`Superpowers` 计划/熔断/反盲从协议），并经过真实 A/B/C 盲测与 Chrome 实机闭环反哺优化。

## 6 技能全生命周期闭环

| 阶段 | 技能 | 中文名 | 核心机制 | 确定性脚本 |
|---|---|---|---|---|
| 上游立项 | `spec-forge` | 规格锚定与方案评审 | ≤3 问苏格拉底澄清（需求充分时免追问直出）+ 否决备选 + 双段式 `spec.md` | `spec_lint.py` |
| 排障攻坚 | `bug-hunter` | 证据驱动根因排障 | 最小复现 → 环境排污 → 二分取证 → **三击架构熔断** → 红→绿回归 + 同类扫描 | `triage_check.py` |
| 性能专项 | `perf-doctor` | 量化性能优化 | 排窗口/rAF 节流与冷启动 → ≥5 轮同环境基线 → Profile 热点 → A/B 统计，禁画质/精度抵债 | `bench_compare.py` |
| 架构品味 | `code-craft` | 代码审查与安全重构 | P0/P1/P2 PR 评审 + 无锁不重构小步等价变换 + **反盲从评审接收协议**（支持 `.html` 内联 `<script>`） | `complexity_scan.py` |
| 视觉美学 | `ui-polish` | 界面美学打磨 | **14 张 CSV（686 条中英双语 BM25 知识库，含 18 套主流设计系统/游戏 UI 框架 + 17 套交互与工程配方）+ `component-rules.md` / `treasure-atlas.md`（600+ 实抓端点）+ `DESIGN.md`** + 4 场景模式 + 5 动词流 + 11 条静态廉价味/A11y 门禁 + Chrome 三视口实拍 | `design_search.py`, `contrast_check.py`, `ui_lint.py`, `visual_capture.py` |
| 收口总闸 | `jiu-jiu-wei-gong` | 久久为功 | 复杂度守恒 + 三族十问 + 跨技能接缝审查 + `.audit-scope.json` + **无 Git `--files` 兜底** + 新鲜门禁聚合 | `audit_scope.py`, `run_gates.py` |

## 统一工程规格

1. **薄路由 + 渐进披露**：所有 `SKILL.md` 均 ≤100 行，只做触发、边界、锚点与路由。
2. **反偷懒可证伪**：每个技能均有 `Red Flags — STOP`、固定报告骨架、确定性脚本，套件自带 [STRESS_TESTS.md](./STRESS_TESTS.md) 抗合理化压测题库。
3. **零编造经验库**：各技能的 `gotchas.md` 严守 2/3 门槛（可重复、代价高、代码里看不见），只收录实战实测真坑。
4. **跨宿主一键移植**：全员内置 OpenAI 与豆包双宿主配置，配合 `scripts/install_suite.py` 可零拷贝挂载到 `.agents/skills.json`，也可整包复制到任意项目、豆包 `.user_skills` 或全局目录。

## 快速命令

```bash
# 1. 全套件总自检（6 技能 smoke + 路由 + 触发词零冲突 + 14 张 CSV/JSON 校验 + 全脚本 --help 实跑）
python dev-skill-suite/scripts/suite_smoke_test.py

# 2. 挂载到任意项目 .agents/skills.json（零拷贝）
python dev-skill-suite/scripts/install_suite.py --mode mount --project . --write

# 3. 完整复制 6 个技能到目标目录（如另一项目 / 豆包 .user_skills / ~/.claude/skills）
python dev-skill-suite/scripts/install_suite.py --mode copy --target <目标skills目录> --write

# 4. 将 36 行总控薄壳幂等写入 AGENTS.md / CLAUDE.md
python dev-skill-suite/scripts/install_suite.py --install-router --target AGENTS.md --write --create
```
