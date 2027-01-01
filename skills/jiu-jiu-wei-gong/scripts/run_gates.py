#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""run_gates.py — 收口新鲜验证门禁聚合器（Fresh Verification Output）。

读取项目根 `.audit-scope.json` 的 `gates` 配置，或通过 `--cmd` 显式传入命令，
逐条现场重新执行并记录真实退出码、耗时与尾部输出，生成可直接粘贴进 `audit-report.md` 的 Markdown 验证区块。

用法：
    python scripts/run_gates.py --root .
    python scripts/run_gates.py --cmd "tests=pytest -q" --cmd "build=npm run build"
    python scripts/run_gates.py --root . --json

退出码：0 全部门禁退出码为 0；1 有至少一条门禁失败；2 无可执行门禁或参数错误。
"""

from __future__ import annotations

import argparse
import datetime
import json
import subprocess
import sys
import time
from pathlib import Path


def load_gates_from_config(root: Path) -> list[dict[str, str]]:
    cfg = root / ".audit-scope.json"
    if not cfg.is_file():
        return []
    try:
        data = json.loads(cfg.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    raw_gates = data.get("gates", [])
    gates: list[dict[str, str]] = []
    for item in raw_gates:
        if isinstance(item, dict) and item.get("cmd"):
            gates.append({"name": str(item.get("name") or item["cmd"]), "cmd": str(item["cmd"])})
        elif isinstance(item, str) and item.strip():
            gates.append({"name": item.strip(), "cmd": item.strip()})
    return gates


def parse_cli_cmds(raw_cmds: list[str]) -> list[dict[str, str]]:
    gates: list[dict[str, str]] = []
    for item in raw_cmds:
        if "=" in item:
            name, cmd = item.split("=", 1)
            gates.append({"name": name.strip() or cmd.strip(), "cmd": cmd.strip()})
        else:
            gates.append({"name": item.strip(), "cmd": item.strip()})
    return gates


def run_one(gate: dict[str, str], cwd: Path, timeout_sec: int) -> dict:
    started = time.perf_counter()
    try:
        proc = subprocess.run(
            gate["cmd"],
            cwd=str(cwd),
            shell=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout_sec,
        )
        rc = proc.returncode
        combined = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
    except subprocess.TimeoutExpired:
        rc = 124
        combined = f"超时（>{timeout_sec}s）"
    elapsed = round(time.perf_counter() - started, 2)
    tail_lines = [ln for ln in combined.strip().splitlines() if ln.strip()][-5:]
    return {
        "name": gate["name"],
        "cmd": gate["cmd"],
        "exit_code": rc,
        "passed": rc == 0,
        "duration_sec": elapsed,
        "tail": tail_lines,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="现场执行验证门禁并输出可粘贴进 audit-report.md 的新鲜证据块")
    parser.add_argument("--root", default=".", help="执行命令的工作目录")
    parser.add_argument("--cmd", action="append", default=[], help="显式门禁，格式 '名称=命令' 或直接 '命令'")
    parser.add_argument("--timeout", type=int, default=180, help="单条门禁超时秒数（默认 180）")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    gates = parse_cli_cmds(args.cmd) if args.cmd else load_gates_from_config(root)
    if not gates:
        print("未找到门禁命令：请传 --cmd '名称=命令'，或在项目根 .audit-scope.json 中配置 gates。", file=sys.stderr)
        return 2

    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    results = [run_one(g, root, args.timeout) for g in gates]
    failed = sum(1 for r in results if not r["passed"])

    if args.json:
        print(json.dumps({
            "timestamp": ts,
            "root": str(root),
            "passed": len(results) - failed,
            "failed": failed,
            "results": results,
        }, ensure_ascii=False, indent=2))
    else:
        print(f"## 门禁实测（新鲜执行于 {ts}）")
        for r in results:
            tag = "PASS" if r["passed"] else "FAIL"
            print(f"- [{tag}] **{r['name']}**: `{r['cmd']}` → exit {r['exit_code']}（{r['duration_sec']}s）")
            if not r["passed"] and r["tail"]:
                for line in r["tail"]:
                    print(f"    > {line}")
        print(f"\n汇总：{len(results) - failed}/{len(results)} 通过，{failed} 失败")

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
