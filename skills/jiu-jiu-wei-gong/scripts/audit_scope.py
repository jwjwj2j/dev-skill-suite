#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""audit_scope.py — 机械算本轮改动范围与高风险面，给「久久为功」定档提供底数。

支持项目级配置 `.audit-scope.json`（放在仓库根），可选字段：
    {
      "high_risk_paths": ["src/physics/", "core/billing"],
      "high_risk_code_patterns": ["unsafe_raw_eval"],
      "ignore_paths": ["dist/", "package-lock.json"],
      "gates": [{"name": "build", "cmd": "npm run build"}]
    }

用法：
    python audit_scope.py
    python audit_scope.py --range main..HEAD
    python audit_scope.py --last 3
    python audit_scope.py --root <repo> --json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys

STRING_LITERAL_RE = re.compile(
    r"""(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)"""
)

CONTROL_RE = re.compile(
    r"\b(if|elif|else|for|while|switch|case|match|catch|try|throw|break|continue|yield|await)\b"
    r"|&&|\|\|"
    r"|(?<!\?)\?(?![.?:])"
)

COMMENT_PREFIXES = (
    "//", "#", "/*", "*", "*/", "<!--", "-->", "--", '"""', "'''", ";",
)

HUNK_HEADER_RE = re.compile(r"^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@")

HIGH_RISK_PATH_RE = re.compile(
    r"(^|[/_.-])("
    r"auth|login|logout|session|token|jwt|oauth|perm|permission|rbac|acl|"
    r"security|crypto|secret|credential|"
    r"pay|payment|billing|invoice|order|wallet|refund|ledger|"
    r"migrat\w*|schema|sql|lock|mutex|semaphore|queue|worker|state[-_]?machine|"
    r"middleware|guard"
    r")([/_.-]|\.|$)",
    re.IGNORECASE,
)

HIGH_RISK_CODE_RE = re.compile(
    r"\b("
    r"jwt|bcrypt|argon2|scrypt|pbkdf2|hmac|createCipher\w*|"
    r"SELECT\s+.+\s+FROM|DELETE\s+FROM|UPDATE\s+\w+\s+SET|DROP\s+TABLE|ALTER\s+TABLE|"
    r"BEGIN\s+TRANSACTION|COMMIT|ROLLBACK|"
    r"innerHTML|dangerouslySetInnerHTML|child_process|subprocess|"
    r"Authorization|Set-Cookie"
    r")\b|\b(eval|exec)\s*\(",
    re.IGNORECASE,
)


def load_project_config(root: str) -> dict:
    cfg_path = os.path.join(root, ".audit-scope.json")
    if not os.path.isfile(cfg_path):
        return {}
    try:
        with open(cfg_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def run_git(root: str, args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", root, *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def find_repo_root(start: str) -> str | None:
    proc = run_git(start, ["rev-parse", "--show-toplevel"])
    return proc.stdout.strip() if proc.returncode == 0 else None


def unquote_path(path: str) -> str:
    path = path.strip()
    if len(path) >= 2 and path[0] == '"' and path[-1] == '"':
        path = path[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    return path


def strip_ab_prefix(path: str) -> str:
    path = unquote_path(path)
    return path[2:] if path.startswith(("a/", "b/")) else path


def has_new_control(line: str) -> bool:
    return bool(CONTROL_RE.search(STRING_LITERAL_RE.sub('""', line)))


def line_is_comment(line: str, state: dict) -> bool:
    stripped = line.strip()
    if not stripped:
        return True
    if state.get("doc"):
        if stripped.count(state["doc"]) % 2 == 1:
            state["doc"] = None
        return True
    if state.get("block"):
        if state["block"] in stripped:
            state["block"] = None
        return True
    if stripped.startswith("/*"):
        if "*/" not in stripped[2:]:
            state["block"] = "*/"
        return True
    if stripped.startswith("<!--"):
        if "-->" not in stripped[4:]:
            state["block"] = "-->"
        return True
    for quote in ('"""', "'''"):
        if stripped.startswith(quote):
            if stripped.count(quote) % 2 == 1:
                state["doc"] = quote
            return True
    return any(stripped.startswith(prefix) for prefix in COMMENT_PREFIXES)


def build_disk_comment_map(root: str, rel_path: str, cache: dict[str, set[int] | None]) -> set[int] | None:
    if rel_path in cache:
        return cache[rel_path]
    abs_path = os.path.join(root, rel_path)
    if not os.path.isfile(abs_path):
        cache[rel_path] = None
        return None
    try:
        with open(abs_path, "rb") as handle:
            data = handle.read()
    except OSError:
        cache[rel_path] = None
        return None
    if b"\x00" in data[:8192]:
        cache[rel_path] = None
        return None
    comment_lines: set[int] = set()
    state: dict = {}
    for lineno, body in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
        if line_is_comment(body, state):
            comment_lines.add(lineno)
    cache[rel_path] = comment_lines
    return comment_lines


def path_is_ignored(path: str, ignore_patterns: list[str]) -> bool:
    norm = path.replace("\\", "/")
    for pat in ignore_patterns:
        p = pat.replace("\\", "/")
        if norm == p or norm.startswith(p.rstrip("/") + "/") or p in norm:
            return True
    return False


def new_record(path: str, custom_path_res: list[re.Pattern], untracked: bool = False) -> dict:
    reasons: list[str] = []
    if HIGH_RISK_PATH_RE.search(path):
        reasons.append("高风险路径")
    if any(r.search(path) for r in custom_path_res):
        reasons.append("项目配置高风险路径")
    return {
        "added": 0,
        "deleted": 0,
        "added_code": 0,
        "deleted_code": 0,
        "new_control": False,
        "high_risk": bool(reasons),
        "high_risk_reasons": reasons,
        "binary": False,
        "untracked": untracked,
    }


def mark_code_high_risk(rec: dict, body: str, custom_code_res: list[re.Pattern]) -> None:
    m = HIGH_RISK_CODE_RE.search(body)
    if m:
        rec["high_risk"] = True
        tag = f"高风险代码({m.group(0).strip()[:20]})"
        if tag not in rec["high_risk_reasons"] and len(rec["high_risk_reasons"]) < 3:
            rec["high_risk_reasons"].append(tag)
    for cre in custom_code_res:
        cm = cre.search(body)
        if cm:
            rec["high_risk"] = True
            tag = f"配置高风险({cm.group(0).strip()[:20]})"
            if tag not in rec["high_risk_reasons"] and len(rec["high_risk_reasons"]) < 3:
                rec["high_risk_reasons"].append(tag)


def parse_diff(
    text: str,
    rows: dict,
    root: str,
    custom_path_res: list[re.Pattern],
    custom_code_res: list[re.Pattern],
    use_disk_comments: bool = False,
) -> None:
    current_path: str | None = None
    current: dict | None = None
    pending_old: str | None = None
    in_hunk = False
    new_lineno = 0
    states: dict[str, dict] = {}
    disk_comment_cache: dict[str, set[int] | None] = {}

    for line in text.splitlines():
        if line.startswith("diff --git "):
            current_path = None
            current = None
            pending_old = None
            in_hunk = False
            _left, sep, right = line[len("diff --git "):].partition(" b/")
            if sep:
                current_path = unquote_path(right)
                current = rows.setdefault(current_path, new_record(current_path, custom_path_res))
            continue

        if line.startswith("--- "):
            raw = line[4:].strip()
            pending_old = None if raw == "/dev/null" else strip_ab_prefix(raw)
            continue

        if line.startswith("+++ "):
            raw = line[4:].strip()
            if raw == "/dev/null":
                if pending_old:
                    current_path = pending_old
                    current = rows.setdefault(pending_old, new_record(pending_old, custom_path_res))
            else:
                current_path = strip_ab_prefix(raw)
                current = rows.setdefault(current_path, new_record(current_path, custom_path_res))
            continue

        if line.startswith("@@"):
            in_hunk = True
            m = HUNK_HEADER_RE.match(line)
            new_lineno = int(m.group(2)) if m else 0
            continue

        if line.startswith("Binary files ") and " differ" in line:
            if current is not None:
                current["binary"] = True
            continue

        if not in_hunk or current is None or current_path is None:
            continue

        if line.startswith("+") and not line.startswith("+++"):
            current["added"] += 1
            body = line[1:]
            comment_map = (
                build_disk_comment_map(root, current_path, disk_comment_cache)
                if use_disk_comments and new_lineno > 0
                else None
            )
            if comment_map is not None:
                is_comment = new_lineno in comment_map
            else:
                is_comment = line_is_comment(body, states.setdefault(current_path, {}))
            if not is_comment:
                current["added_code"] += 1
                if has_new_control(body):
                    current["new_control"] = True
                mark_code_high_risk(current, body, custom_code_res)
            if new_lineno > 0:
                new_lineno += 1
        elif line.startswith("-") and not line.startswith("---"):
            current["deleted"] += 1
            body = line[1:]
            if not line_is_comment(body, states.setdefault(current_path + "::del", {})):
                current["deleted_code"] += 1
                mark_code_high_risk(current, body, custom_code_res)


def count_untracked(
    root: str,
    rows: dict,
    custom_path_res: list[re.Pattern],
    custom_code_res: list[re.Pattern],
) -> None:
    proc = run_git(root, ["ls-files", "--others", "--exclude-standard"])
    if proc.returncode != 0:
        return
    for rel in proc.stdout.splitlines():
        rel = rel.strip()
        if not rel:
            continue
        abs_path = os.path.join(root, rel)
        rec = rows.setdefault(rel, new_record(rel, custom_path_res, untracked=True))
        try:
            with open(abs_path, "rb") as handle:
                data = handle.read()
        except OSError:
            continue
        if b"\x00" in data[:8192]:
            rec["binary"] = True
            continue
        state: dict = {}
        for body in data.decode("utf-8", errors="replace").splitlines():
            rec["added"] += 1
            if not line_is_comment(body, state):
                rec["added_code"] += 1
                if has_new_control(body):
                    rec["new_control"] = True
                mark_code_high_risk(rec, body, custom_code_res)


def build_summary(rows: dict, root: str, ignore_patterns: list[str]) -> dict:
    files = []
    for path, rec in rows.items():
        if path_is_ignored(path, ignore_patterns):
            continue
        if rec["added"] == 0 and rec["deleted"] == 0 and not rec["untracked"]:
            continue
        entry = dict(rec)
        entry["path"] = path
        files.append(entry)
    files.sort(key=lambda item: (item["added_code"] + item["deleted_code"]), reverse=True)

    changed_code = sum(f["added_code"] + f["deleted_code"] for f in files)
    total_added_code = sum(f["added_code"] for f in files)
    total_deleted_code = sum(f["deleted_code"] for f in files)

    deleted_files = [
        f["path"]
        for f in files
        if f["deleted_code"] > 0 and f["added_code"] == 0 and not os.path.exists(os.path.join(root, f["path"]))
    ]
    high_risk_files = [f["path"] for f in files if f["high_risk"]]

    if len(files) == 0:
        verdict = "none"
        label = "无改动（工作区干净或该范围无代码变更）"
        reasons = ["未检测到文件变更"]
    elif len(files) > 10 or changed_code > 3000:
        verdict = "slice"
        label = "需切片（每片一份报告，切片间接口单独过第 1/2/5 问）"
        reasons = []
        if len(files) > 10:
            reasons.append(f"改动 {len(files)} 个文件（>10）")
        if changed_code > 3000:
            reasons.append(f"代码改动 {changed_code} 行（>3000）")
    elif len(files) == 1 and changed_code < 20 and not files[0]["new_control"] and not deleted_files and not high_risk_files:
        verdict = "fast"
        label = "快档（只跑第 1、2、5 问；命中即升档）"
        reasons = ["单文件", f"代码改动 {changed_code} 行（<20）", "无新控制流", "未触及高风险面"]
    elif len(files) <= 3 and changed_code <= 120 and not deleted_files and not high_risk_files:
        verdict = "full_single"
        label = "标准全套·单审（十问全跑；命中 >=2 缺陷或第 1/3/7/9 问时自动升双审）"
        reasons = [f"{len(files)} 个文件（<=3）", f"代码改动 {changed_code} 行（<=120）", "未触及高风险面"]
        if any(f["new_control"] for f in files):
            reasons.append("有新控制流：" + "、".join([f["path"] for f in files if f["new_control"]][:3]))
    else:
        verdict = "full_dual"
        label = "全套 + 双审（自写代码叠加双审；非自写走单审）"
        reasons = []
        if len(files) > 3:
            reasons.append(f"{len(files)} 个文件（>3）")
        if changed_code > 120:
            reasons.append(f"代码改动 {changed_code} 行（>120）")
        if high_risk_files:
            reasons.append("触及高风险面：" + "、".join(high_risk_files[:3]))
        if deleted_files:
            reasons.append("整文件删除：" + "、".join(deleted_files[:3]))
        if any(f["new_control"] for f in files):
            reasons.append("有新控制流：" + "、".join([f["path"] for f in files if f["new_control"]][:3]))

    return {
        "files": files,
        "totals": {
            "files": len(files),
            "added_code": total_added_code,
            "deleted_code": total_deleted_code,
            "changed_code": changed_code,
            "high_risk_files": high_risk_files,
        },
        "verdict": verdict,
        "verdict_label": label,
        "reasons": reasons,
    }


def group_slices(files: list[dict]) -> list[dict]:
    """按目录前两段把大改动拆成建议切片，方便超过 10 个文件时分片出报告。"""
    buckets: dict[str, list[dict]] = {}
    for item in files:
        parts = item["path"].replace("\\", "/").split("/")
        key = "/".join(parts[:2]) if len(parts) >= 3 else (parts[0] if len(parts) >= 2 else ".")
        buckets.setdefault(key, []).append(item)
    slices = []
    for key in sorted(buckets):
        items = buckets[key]
        slices.append({
            "slice": key,
            "files": len(items),
            "added_code": sum(f["added_code"] for f in items),
            "deleted_code": sum(f["deleted_code"] for f in items),
            "high_risk": any(f["high_risk"] for f in items),
            "paths": [f["path"] for f in items],
        })
    return slices


def print_human(meta: str, root: str, summary: dict, has_cfg: bool, show_slices: bool = False) -> None:
    print(f"[范围] {meta}")
    print(f"[仓库] {root}" + ("（已加载 .audit-scope.json）" if has_cfg else ""))
    print("")
    print(
        f"文件 {summary['totals']['files']} 个 | "
        f"代码改动 +{summary['totals']['added_code']} / "
        f"-{summary['totals']['deleted_code']}（合计 {summary['totals']['changed_code']} 行）"
    )
    print("")
    print("路径\t+代码\t-代码\t新控制流\t高风险")
    for item in summary["files"]:
        flag = "!" if item["new_control"] else "-"
        risk = "!" if item["high_risk"] else "-"
        note = []
        if item["binary"]:
            note.append("binary")
        if item["untracked"]:
            note.append("untracked")
        if item["high_risk_reasons"]:
            note.extend(item["high_risk_reasons"])
        suffix = ("  (" + ", ".join(note) + ")") if note else ""
        print(f"{item['path']}{suffix}\t{item['added_code']}\t{item['deleted_code']}\t{flag}\t{risk}")
    print("")
    print(f"[档位底数] {summary['verdict_label']}")
    if summary["reasons"]:
        print("  理由：" + "；".join(summary["reasons"]))
    if summary["verdict"] == "none":
        print("[双审] 当前范围无代码改动；若改动已提交，请用 --last N 或 --range 指定范围。")
    elif summary["verdict"] == "full_single":
        print("[双审] 常规中低风险改动可先单审；若命中 >=2 条缺陷或第 1/3/7/9 问任一条，自动升双审。")
    elif summary["verdict"] in ("full_dual", "slice"):
        print("[双审] 这批代码若是你自己写的（默认是），叠加双审；不是你写的，单审就够。")
    else:
        print("[双审] 快档不强制双审；若第 1/2/5 问命中非琐碎缺陷，升档并重判双审。")
    print("[下一步] 圈改动单元并写 `路径:行`；认领不了的 hunk 单独记一笔。")
    if show_slices or summary["verdict"] == "slice":
        slices = summary.get("slices") or group_slices(summary["files"])
        if len(slices) > 1:
            print("")
            print("[建议切片]")
            for sl in slices:
                risk_tag = " !" if sl["high_risk"] else ""
                print(
                    f"  {sl['slice']}{risk_tag} — {sl['files']} 文件 "
                    f"(+{sl['added_code']} / -{sl['deleted_code']})"
                )


def collect_explicit_files(
    targets: list[str],
    base_root: str,
    custom_path_res: list[re.Pattern],
    custom_code_res: list[re.Pattern],
) -> dict:
    """无 git 仓库兜底模式：直接对显式传入的文件或目录计算有效代码行、控制流与高风险面。"""
    skip_dirs = {"node_modules", "dist", "build", ".git", "__pycache__", ".venv", "venv"}
    rows: dict[str, dict] = {}
    file_paths: list[str] = []
    for raw in targets:
        abs_p = os.path.abspath(raw)
        if os.path.isfile(abs_p):
            file_paths.append(abs_p)
        elif os.path.isdir(abs_p):
            for dirpath, dirnames, filenames in os.walk(abs_p):
                dirnames[:] = [d for d in dirnames if d not in skip_dirs]
                for fn in sorted(filenames):
                    file_paths.append(os.path.join(dirpath, fn))

    for abs_p in file_paths:
        try:
            rel = os.path.relpath(abs_p, base_root).replace("\\", "/")
        except ValueError:
            rel = abs_p.replace("\\", "/")
        rec = rows.setdefault(rel, new_record(rel, custom_path_res, untracked=True))
        try:
            with open(abs_p, "rb") as handle:
                data = handle.read()
        except OSError:
            continue
        if b"\x00" in data[:8192]:
            rec["binary"] = True
            continue
        state: dict = {}
        for body in data.decode("utf-8", errors="replace").splitlines():
            rec["added"] += 1
            if not line_is_comment(body, state):
                rec["added_code"] += 1
                if has_new_control(body):
                    rec["new_control"] = True
                mark_code_high_risk(rec, body, custom_code_res)
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="机械算本轮改动范围，给「久久为功」定档提供底数。")
    parser.add_argument("--root", default=".", help="仓库目录（默认当前目录）")
    parser.add_argument("--range", dest="range_spec", help="git range，如 main..HEAD")
    parser.add_argument("--last", type=int, help="最近 N 个提交")
    parser.add_argument("--files", nargs="+", help="无 git 兜底模式：直接扫描指定文件或目录给出档位底数")
    parser.add_argument("--slice", action="store_true", help="按目录分组输出建议切片（>10 文件时自动展示）")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()

    if args.files:
        base_root = os.path.abspath(args.root)
        cfg = load_project_config(base_root)
        custom_path_res = [re.compile(p, re.I) for p in cfg.get("high_risk_paths", []) if isinstance(p, str)]
        custom_code_res = [re.compile(p, re.I) for p in cfg.get("high_risk_code_patterns", []) if isinstance(p, str)]
        ignore_patterns = [p for p in cfg.get("ignore_paths", []) if isinstance(p, str)]
        rows = collect_explicit_files(args.files, base_root, custom_path_res, custom_code_res)
        summary = build_summary(rows, base_root, ignore_patterns)
        if args.slice or summary["verdict"] == "slice":
            summary["slices"] = group_slices(summary["files"])
        meta = f"显式文件列表（无 git 兜底，{len(args.files)} 项入参）"
        if args.json:
            print(json.dumps({"mode": meta, "repo": base_root, "config_loaded": bool(cfg), **summary}, ensure_ascii=False, indent=2))
        else:
            print_human(meta, base_root, summary, bool(cfg), show_slices=args.slice)
        return 0

    root = find_repo_root(os.path.abspath(args.root))
    if not root:
        print("不是 git 仓库，或 git 不可用。可改用 `--files <文件或目录...>` 无 git 兜底模式。", file=sys.stderr)
        return 2

    cfg = load_project_config(root)
    custom_path_res = [re.compile(p, re.I) for p in cfg.get("high_risk_paths", []) if isinstance(p, str)]
    custom_code_res = [re.compile(p, re.I) for p in cfg.get("high_risk_code_patterns", []) if isinstance(p, str)]
    ignore_patterns = [p for p in cfg.get("ignore_paths", []) if isinstance(p, str)]

    use_disk_comments = False
    include_untracked = True

    if args.range_spec:
        meta = f"range {args.range_spec}"
        specs = [["diff", "-U0", "--no-color", args.range_spec]]
        include_untracked = False
    elif args.last:
        include_untracked = False
        count_proc = run_git(root, ["rev-list", "--count", "HEAD"])
        commit_count = int(count_proc.stdout.strip() or "0") if count_proc.stdout.strip().isdigit() else 0
        if commit_count <= 0:
            meta = f"最近 {args.last} 个提交（仓库尚无提交）"
            specs = [["diff", "-U0", "--no-color"]]
        else:
            n = min(args.last, commit_count)
            meta = f"最近 {n} 个提交"
            if n >= commit_count:
                empty_tree = run_git(root, ["hash-object", "-t", "tree", "/dev/null"])
                base = empty_tree.stdout.strip() or "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
                specs = [["diff", "-U0", "--no-color", f"{base}..HEAD"]]
            else:
                specs = [["diff", "-U0", "--no-color", f"HEAD~{n}..HEAD"]]
    else:
        head = run_git(root, ["rev-parse", "--verify", "HEAD"])
        if head.returncode == 0:
            use_disk_comments = True
            meta = "工作区（含暂存）vs HEAD"
            specs = [["diff", "-U0", "--no-color", "HEAD"]]
        else:
            meta = "工作区（含暂存，仓库尚无提交）"
            specs = [["diff", "-U0", "--no-color"], ["diff", "-U0", "--no-color", "--cached"]]

    rows: dict[str, dict] = {}
    errors: list[str] = []
    for spec in specs:
        proc = run_git(root, spec)
        if proc.returncode != 0:
            errors.append(proc.stderr.strip() or ("git " + " ".join(spec) + " 失败"))
            continue
        parse_diff(proc.stdout, rows, root, custom_path_res, custom_code_res, use_disk_comments=use_disk_comments)
    if include_untracked:
        count_untracked(root, rows, custom_path_res, custom_code_res)

    for err in errors:
        print(f"[git] {err}", file=sys.stderr)
    summary = build_summary(rows, root, ignore_patterns)
    if args.slice or summary["verdict"] == "slice":
        summary["slices"] = group_slices(summary["files"])
    if errors and not summary["files"]:
        return 2

    if args.json:
        print(json.dumps({
            "mode": meta,
            "repo": root,
            "config_loaded": bool(cfg),
            **summary,
        }, ensure_ascii=False, indent=2))
    else:
        print_human(meta, root, summary, bool(cfg), show_slices=args.slice)
    return 0


if __name__ == "__main__":
    sys.exit(main())
