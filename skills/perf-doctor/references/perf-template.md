# 性能优化报告骨架（perf-report.md）

```markdown
# 性能优化报告：<目标模块/页面>

## 1. 指标与干净环境确认
- **优化目标**：<指标名称，如 P95 延迟 / 帧时 ms / FPS / 堆内存 MB>
- **环境锁死**：<构建模式、视口/DPR、数据规模、窗口可见性/无节流确认、Warmup 次数>

## 2. 热点诊断（Profile 证据）
- **定位工具**：<cProfile / Chrome Performance / EXPLAIN / 分段计时>
- **主热点**：`路径:行` — 占总耗时 <X%>，瓶颈类型：<CPU / IO / 重排 / DrawCall / GC>

## 3. 单变量改动
- `路径:行` — <具体改法>
- **防抵债确认**：画质/DPR 未降级 ✓ | 计算结果与改前等价 ✓ | 新增缓存含上限与失效 ✓

## 4. A/B 统计对比（scripts/bench_compare.py 原始输出）
```text
<粘贴 bench_compare.py 完整输出>
```

## 5. 回归与接缝交接
- 正确性回归命令：`<命令>` → exit 0
- `jiu-jiu-wei-gong` 重点核验（第 3/6/8/9 问）：已通过 / 待审
```
