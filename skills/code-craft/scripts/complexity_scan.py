#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""complexity_scan.py — 代码结构复杂度与可维护性热点扫描器（零外部依赖）。

用法：
    python scripts/complexity_scan.py src/
    python scripts/complexity_scan.py path/to/file.py path/to/app.ts --json
    python scripts/complexity_scan.py src/ --max-func 60 --max-nest 4 --max-branch 10

能力：
  - Python 文件：使用标准库 ast 精确计算每个函数的行数、最大嵌套深度与分支复杂度（圈复杂度代理）；
  - JS/TS/Go/Rust/Java/C# 等花括号语言：轻量词法扫描函数长度、花括号嵌套深度与分支数；
  - 统一输出超长文件（默认 >400 行）与复杂度超标函数热点，给 PR 评审和重构提供客观数字。

退出码：0 无超标热点；1 存在超标热点；2 路径无效或无源码文件。
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path

CODE_EXTS = {".py", ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx", ".go", ".rs", ".java", ".cs", ".html", ".htm"}
SKIP_DIRS = {"node_modules", "dist", "build", ".git", "__pycache__", ".venv", "venv", ".next"}

BRANCH_RE = re.compile(r"\b(if|else\s+if|elif|for|while|case|catch)\b|&&|\|\||\?(?![.?:])")
JS_FUNC_RE = re.compile(
    r"^\s*(?:export\s+)?(?:default\s+)?(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*\("
    r"|^\s*(?:export\s+)?(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>"
    r"|^\s*(?:public|private|protected|static|async|\s)*([A-Za-z_$][\w$]*)\s*\([^;]*\)\s*\{"
)
CONTROL_NAMES = {"if", "for", "while", "switch", "catch", "constructor", "return"}


def iter_sources(targets: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in targets:
        p = Path(raw)
        if not p.exists():
            continue
        if p.is_file() and p.suffix.lower() in CODE_EXTS:
            files.append(p)
        elif p.is_dir():
            for item in sorted(p.rglob("*")):
                if item.is_file() and item.suffix.lower() in CODE_EXTS:
                    if any(part in SKIP_DIRS for part in item.parts):
                        continue
                    files.append(item)
    return files


def scan_python(path: Path, text: str) -> list[dict]:
    try:
        tree = ast.parse(text, filename=str(path))
    except SyntaxError:
        return []

    BRANCH_NODES = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.With, ast.AsyncWith, ast.IfExp)
    NEST_NODES = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.Try, ast.With, ast.AsyncWith)

    def max_depth(node: ast.AST, depth: int = 0) -> int:
        best = depth
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue
            inc = 1 if isinstance(child, NEST_NODES) else 0
            best = max(best, max_depth(child, depth + inc))
        return best

    def count_branches(node: ast.AST) -> int:
        total = 1
        for child in ast.walk(node):
            if isinstance(child, BRANCH_NODES):
                total += 1
            elif isinstance(child, ast.BoolOp):
                total += max(1, len(child.values) - 1)
            elif hasattr(ast, "match_case") and isinstance(child, ast.match_case):
                total += 1
        return total

    funcs: list[dict] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            end = getattr(node, "end_lineno", node.lineno) or node.lineno
            funcs.append({
                "file": str(path),
                "name": node.name,
                "line": node.lineno,
                "lines": end - node.lineno + 1,
                "max_nest": max_depth(node, 0),
                "branches": count_branches(node),
            })
    return funcs


def scan_brace_lang(path: Path, text: str, line_offset: int = 0) -> list[dict]:
    lines = text.splitlines()
    funcs: list[dict] = []
    i = 0
    n = len(lines)
    while i < n:
        m = JS_FUNC_RE.match(lines[i])
        if m:
            name = next((g for g in m.groups() if g), None)
            if name and name not in CONTROL_NAMES and "{" in lines[i]:
                start = i
                depth = 0
                max_nest = 0
                branches = 1
                j = i
                started = False
                while j < n:
                    ln = lines[j]
                    code_part = re.sub(r"//.*", "", ln)
                    # 忽略 JS 模板插值 ${...} 避免误增嵌套深度
                    code_part = re.sub(r"\$\{[^{}]*\}", "", code_part)
                    opens = code_part.count("{")
                    closes = code_part.count("}")
                    if opens > 0:
                        started = True
                    depth += opens
                    if started:
                        max_nest = max(max_nest, max(0, depth - 1))
                    branches += len(BRANCH_RE.findall(code_part))
                    depth -= closes
                    if started and depth <= 0:
                        break
                    j += 1
                funcs.append({
                    "file": str(path),
                    "name": name,
                    "line": start + 1 + line_offset,
                    "lines": j - start + 1,
                    "max_nest": max_nest,
                    "branches": branches,
                })
                i = j + 1
                continue
        i += 1
    return funcs


def scan_html_scripts(path: Path, text: str) -> list[dict]:
    funcs: list[dict] = []
    for m in re.finditer(r"<script[^>]*>([\s\S]*?)</script>", text, flags=re.I):
        line_offset = text[: m.start(1)].count("\n")
        funcs.extend(scan_brace_lang(path, m.group(1), line_offset=line_offset))
    return funcs


def main() -> int:
    parser = argparse.ArgumentParser(description="代码复杂度与超长函数热点扫描")
    parser.add_argument("targets", nargs="+", help="源码文件或目录")
    parser.add_argument("--max-file", type=int, default=400, help="文件行数阈值（默认 400）")
    parser.add_argument("--max-func", type=int, default=60, help="函数行数阈值（默认 60）")
    parser.add_argument("--max-nest", type=int, default=4, help="嵌套深度阈值（默认 4）")
    parser.add_argument("--max-branch", type=int, default=10, help="分支复杂度阈值（默认 10）")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    files = iter_sources(args.targets)
    if not files:
        print("未找到支持的源码文件。", file=sys.stderr)
        return 2

    long_files: list[dict] = []
    hot_funcs: list[dict] = []

    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        total_lines = len(text.splitlines())
        if total_lines > args.max_file:
            long_files.append({"file": str(f), "lines": total_lines})
        if f.suffix.lower() == ".py":
            funcs = scan_python(f, text)
        elif f.suffix.lower() in {".html", ".htm"}:
            funcs = scan_html_scripts(f, text)
        else:
            funcs = scan_brace_lang(f, text)
        for fn in funcs:
            flags = []
            if fn["lines"] > args.max_func:
                flags.append(f"长函数({fn['lines']}行)")
            if fn["max_nest"] >= args.max_nest:
                flags.append(f"深嵌套({fn['max_nest']}层)")
            if fn["branches"] >= args.max_branch:
                flags.append(f"高分支({fn['branches']})")
            if flags:
                fn["flags"] = flags
                hot_funcs.append(fn)

    hot_funcs.sort(key=lambda x: (x["branches"], x["lines"]), reverse=True)
    payload = {
        "scanned_files": len(files),
        "long_files": long_files,
        "hot_functions": hot_funcs,
    }

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"扫描 {len(files)} 个源码文件 | 超长文件: {len(long_files)} | 复杂度热点函数: {len(hot_funcs)}")
        for lf in long_files:
            print(f"  [FILE] {lf['file']} — {lf['lines']} 行（>{args.max_file}）")
        for fn in hot_funcs[:20]:
            print(
                f"  [FUNC] {fn['file']}:{fn['line']} `{fn['name']}` — "
                f"{fn['lines']}行 / 嵌套{fn['max_nest']} / 分支{fn['branches']}  ({', '.join(fn['flags'])})"
            )
        if not long_files and not hot_funcs:
            print("PASS 未发现超标复杂度热点。")

    return 1 if (long_files or hot_funcs) else 0


if __name__ == "__main__":
    sys.exit(main())
