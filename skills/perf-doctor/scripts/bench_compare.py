#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bench_compare.py — 性能 A/B 采样统计对比脚本（均值 / P50 / P95 / CV 抖动告警）。

用法：
    python scripts/bench_compare.py --before 120,118,125,119,122 --after 68,70,67,69,71 --unit ms
    python scripts/bench_compare.py --before 45,48,46,47,49 --after 118,120,119,117,121 --higher-is-better --unit fps
    python scripts/bench_compare.py --file samples.json
      # samples.json: {"metric":"首屏耗时","unit":"ms","higher_is_better":false,"before":[...],"after":[...]}

退出码：0 有效改善且环境稳定；1 退化或未改善；2 参数错误或样本不足(<3)。
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from pathlib import Path


def parse_nums(raw: str) -> list[float]:
    parts = [p.strip() for p in raw.replace(" ", ",").split(",") if p.strip()]
    return [float(p) for p in parts]


def percentile(sorted_vals: list[float], pct: float) -> float:
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return sorted_vals[0]
    k = (len(sorted_vals) - 1) * pct
    lo = math.floor(k)
    hi = math.ceil(k)
    if lo == hi:
        return sorted_vals[lo]
    return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (k - lo)


def summarize(vals: list[float]) -> dict:
    s = sorted(vals)
    mean = statistics.mean(s)
    stdev = statistics.stdev(s) if len(s) >= 2 else 0.0
    cv = (stdev / abs(mean) * 100.0) if mean != 0 else 0.0
    return {
        "n": len(s),
        "min": s[0],
        "p50": percentile(s, 0.50),
        "p95": percentile(s, 0.95),
        "max": s[-1],
        "mean": mean,
        "stdev": stdev,
        "cv_pct": cv,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="性能 A/B 采样统计对比（自动检测抖动污染）")
    parser.add_argument("--before", help="改前样本（逗号分隔数字）")
    parser.add_argument("--after", help="改后样本（逗号分隔数字）")
    parser.add_argument("--file", help="JSON 样本文件")
    parser.add_argument("--metric", default="指标", help="指标名")
    parser.add_argument("--unit", default="", help="单位（ms/fps/MB/s）")
    parser.add_argument("--higher-is-better", action="store_true", help="越大越好（如 FPS/QPS）；默认越小越好（如 ms/MB）")
    parser.add_argument("--min-gain", type=float, default=3.0, help="认定有效改善的最小百分比阈值（默认 3%%）")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    metric = args.metric
    unit = args.unit
    higher = args.higher_is_better

    if args.file:
        data = json.loads(Path(args.file).read_text(encoding="utf-8"))
        before = [float(x) for x in data["before"]]
        after = [float(x) for x in data["after"]]
        metric = data.get("metric", metric)
        unit = data.get("unit", unit)
        higher = bool(data.get("higher_is_better", higher))
    elif args.before and args.after:
        before = parse_nums(args.before)
        after = parse_nums(args.after)
    else:
        parser.print_help()
        return 2

    if len(before) < 3 or len(after) < 3:
        print("样本数过少：before 与 after 各至少需要 3 轮样本（建议 >=5 轮），单次采样不可采信。", file=sys.stderr)
        return 2

    sb = summarize(before)
    sa = summarize(after)

    # 基于更稳健的中位数 P50 计算改善幅度，同时展示均值与 P95
    if sb["p50"] == 0:
        gain_pct = 0.0
    elif higher:
        gain_pct = (sa["p50"] - sb["p50"]) / abs(sb["p50"]) * 100.0
    else:
        gain_pct = (sb["p50"] - sa["p50"]) / abs(sb["p50"]) * 100.0

    warnings: list[str] = []
    if len(before) < 5 or len(after) < 5:
        warnings.append("样本轮数 < 5，建议补采至 >=5 轮提高置信度")
    if sb["cv_pct"] > 15.0 or sa["cv_pct"] > 15.0:
        warnings.append(
            f"采样抖动偏高（before CV={sb['cv_pct']:.1f}%, after CV={sa['cv_pct']:.1f}% > 15%），"
            "疑似存在后台节流、GC 或冷启动污染，请稳环境复测"
        )

    if gain_pct >= args.min_gain:
        verdict = "IMPROVED"
    elif gain_pct <= -args.min_gain:
        verdict = "REGRESSED"
    else:
        verdict = "NO_SIGNIFICANT_CHANGE"

    payload = {
        "metric": metric,
        "unit": unit,
        "higher_is_better": higher,
        "before": sb,
        "after": sa,
        "p50_gain_pct": round(gain_pct, 2),
        "verdict": verdict,
        "warnings": warnings,
    }

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        u = f" {unit}" if unit else ""
        direction = "越大越好" if higher else "越小越好"
        print(f"[性能对比] {metric}（{direction}）")
        print(f"  Before (n={sb['n']}): mean={sb['mean']:.2f}{u} | P50={sb['p50']:.2f}{u} | P95={sb['p95']:.2f}{u} | CV={sb['cv_pct']:.1f}%")
        print(f"  After  (n={sa['n']}): mean={sa['mean']:.2f}{u} | P50={sa['p50']:.2f}{u} | P95={sa['p95']:.2f}{u} | CV={sa['cv_pct']:.1f}%")
        print(f"  结论：{verdict}（P50 净改善 {gain_pct:+.2f}%）")
        for w in warnings:
            print(f"  [WARN] {w}")

    return 0 if verdict == "IMPROVED" else 1


if __name__ == "__main__":
    sys.exit(main())
