#!/usr/bin/env python3
"""Run deterministic quality assertions defined in evals/evals.json.

Assertion types:
  contains_all / contains_none : list[str]
  script_errors_max / script_errors_min : int (ERROR-level findings from check_prompt)
  rules_include : list[str] (rule IDs found by check_prompt)
  max_chars : int (non-whitespace characters)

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
        if "file" in case:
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
