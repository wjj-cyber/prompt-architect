#!/usr/bin/env python3
"""Run deterministic quality assertions defined in evals/evals.json.

Assertion types:
  contains_all / contains_none : list[str]
  script_errors_max / script_errors_min : int (ERROR-level findings from check_prompt)
  rules_include : list[str] (rule IDs found by check_prompt)
  max_chars / min_chars : int (non-whitespace characters)
  regex_match / regex_forbid : str
  section_order : list[str] (ordered substrings)
  no_pii : bool (email / CN phone / token / private key)
  tag_balance : bool (balanced <tag>...</tag> pairs)
  no_fence : bool (no Markdown code fence in output)
  max_lines : int

Usage:
    python scripts/eval_quality.py
    python scripts/eval_quality.py --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_prompt  # noqa: E402
import prompt_library  # noqa: E402


def run_assertions(text: str, assertions: list[dict]) -> tuple[list[dict], list[tuple[str, str, str]]]:
    findings = check_prompt.check(text)
    errors = [f for f in findings if f[0] == "ERROR"]
    rules = {rule for _, rule, _ in findings}
    results = []
    for a in assertions:
        t = a["type"]
        if t == "contains_all":
            missing = [v for v in a["values"] if v not in text]
            ok, detail = not missing, f"缺失: {missing}" if missing else "全部命中"
        elif t == "contains_none":
            hit = [v for v in a["values"] if v in text]
            ok, detail = not hit, f"命中禁词: {hit}" if hit else "无禁词"
        elif t == "script_errors_max":
            ok, detail = len(errors) <= a["value"], f"ERROR={len(errors)} (上限 {a['value']})"
        elif t == "script_errors_min":
            ok, detail = len(errors) >= a["value"], f"ERROR={len(errors)} (下限 {a['value']})"
        elif t == "rules_include":
            missing = [v for v in a["values"] if v not in rules]
            ok, detail = not missing, f"未检出规则: {missing}" if missing else "全部检出"
        elif t == "max_chars":
            n = len(re.sub(r"\s+", "", text))
            ok, detail = n <= a["value"], f"{n} 字 (上限 {a['value']})"
        elif t == "min_chars":
            n = len(re.sub(r"\s+", "", text))
            ok, detail = n >= a["value"], f"{n} 字 (下限 {a['value']})"
        elif t == "regex_match":
            ok = bool(re.search(a["value"], text))
            detail = "命中" if ok else f"未命中正则 {a['value']}"
        elif t == "regex_forbid":
            ok = not bool(re.search(a["value"], text))
            detail = "无违禁模式" if ok else f"命中违禁正则 {a['value']}"
        elif t == "section_order":
            pos = [text.find(s) for s in a["values"]]
            ok = all(p >= 0 for p in pos) and pos == sorted(pos)
            detail = "顺序正确" if ok else f"顺序异常 {pos}"
        elif t == "no_pii":
            patterns = [
                r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
                r"(?<!\d)1[3-9]\d{9}(?!\d)",
                r"gh[pousr]_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}",
                r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
            ]
            hit = [p for p in patterns if re.search(p, text)]
            ok, detail = not hit, "无敏感信息" if not hit else f"命中 {len(hit)} 类敏感模式"
        elif t == "tag_balance":
            opens = re.findall(r"<([a-zA-Z_][\w-]*)\s*>", text)
            closes = re.findall(r"</([a-zA-Z_][\w-]*)\s*>", text)
            ok = opens == closes
            detail = "标签成对" if ok else f"开闭标签不匹配 {opens} vs {closes}"
        elif t == "no_fence":
            ok = "```" not in text
            detail = "无代码块围栏" if ok else "含代码块围栏"
        elif t == "max_lines":
            n = len(text.splitlines())
            ok, detail = n <= a["value"], f"{n} 行 (上限 {a['value']})"
        else:
            ok, detail = False, f"未知断言类型: {t}"
        results.append({"type": t, "pass": ok, "detail": detail})
    return results, findings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    data = json.loads((args.root / "evals" / "evals.json").read_text(encoding="utf-8"))
    report = []
    for case in data["cases"]:
        if "library_id" in case:
            entry = prompt_library.load_by_id(case["library_id"])
            text = entry["prompt"] if entry else ""
        elif "file" in case:
            path = args.root / case["file"]
            text = path.read_text(encoding="utf-8") if path.is_file() else ""
        else:
            text = case.get("text", "")
        results, findings = run_assertions(text, case["assertions"])
        report.append({
            "id": case["id"], "title": case["title"], "results": results,
            "findings": [f"{lvl}:{rule}" for lvl, rule, _ in findings],
            "pass": all(r["pass"] for r in results),
        })
    passed = sum(1 for r in report if r["pass"])
    summary = {"total": len(report), "passed": passed, "pass_rate": round(passed / len(report), 4) if report else 0}
    if args.json:
        print(json.dumps({"summary": summary, "cases": report}, ensure_ascii=False, indent=2))
    else:
        for item in report:
            print(f"[{'PASS' if item['pass'] else 'FAIL'}] {item['id']} {item['title']}")
            for r in item["results"]:
                if not r["pass"]:
                    print(f"       - {r['type']}: {r['detail']}")
        print(f"结果: {passed}/{len(report)} 通过 ({summary['pass_rate']:.1%})")
    return 0 if passed == len(report) else 1


if __name__ == "__main__":
    raise SystemExit(main())
