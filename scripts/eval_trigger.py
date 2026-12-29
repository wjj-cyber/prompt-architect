#!/usr/bin/env python3
"""Offline baseline trigger evaluation for the prompt-architect description.

Two modes:
  1. Default (offline): lexical overlap scoring + threshold sweep; no API/CLI needed.
  2. --model-cmd "your-cli -p": ask an external model to judge each query and parse yes/no.

Usage:
    python scripts/eval_trigger.py
    python scripts/eval_trigger.py --json
    python scripts/eval_trigger.py --model-cmd "glm -p"
"""

from __future__ import annotations

import argparse
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

STOPWORDS = {
    "的", "了", "和", "是", "在", "我", "你", "他", "把", "给", "一个", "一下",
    "怎么", "什么", "可以", "帮我", "给我", "这个", "那个", "要不要", "吗", "呢",
    "the", "a", "an", "to", "of", "for", "and", "is", "in", "on", "with",
}


def load_description(root: Path) -> str:
    text = (root / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        raise ValueError("SKILL.md 缺少 frontmatter")
    d = re.search(r"(?m)^description:\s*(.+?)\s*$", m.group(1))
    if not d:
        raise ValueError("frontmatter 缺少 description")
    return d.group(1).strip().strip('"\'')


def features(text: str) -> set[str]:
    """Chinese character bigrams + ASCII words, lightweight and dependency-free."""
    out: set[str] = set()
    for word in re.findall(r"[A-Za-z0-9._+-]{2,}", text.lower()):
        if word not in STOPWORDS:
            out.add(word)
    for run in re.findall(r"[\u4e00-\u9fff]+", text):
        if len(run) == 1:
            if run not in STOPWORDS:
                out.add(run)
            continue
        for i in range(len(run) - 1):
            bg = run[i:i + 2]
            if bg not in STOPWORDS:
                out.add(bg)
    return out


ACTION_PATTERN = re.compile(
    r"提示词|prompt|写|改|优化|重写|生成|创意|点子|拍什么|描述|手崩|糊|风格不对|评价|"
    r"怎么写|怎么描述|帮.*写|出图|台词|分镜",
    re.I,
)


def score_query(query: str, desc_features: set[str]) -> float:
    qf = features(query)
    if not qf:
        return 0.0
    coverage = len(qf & desc_features) / len(qf)
    # Tool/model names alone (pricing, install errors, product comparison) are weak signals;
    # require a creation/editing/review intent to avoid false positives.
    return coverage if ACTION_PATTERN.search(query) else coverage * 0.35


def evaluate_lexical(cases: list[dict], description: str) -> dict:
    desc_f = features(description)
    scored = [
        {
            "id": c["id"],
            "query": c["query"],
            "should_trigger": c["should_trigger"],
            "score": round(score_query(c["query"], desc_f), 4),
            "missing": sorted(features(c["query"]) - desc_f),
        }
        for c in cases
    ]
    best = None
    for i in range(0, 101):
        threshold = i / 100
        tp = sum(1 for s in scored if s["should_trigger"] and s["score"] >= threshold)
        fn = sum(1 for s in scored if s["should_trigger"] and s["score"] < threshold)
        fp = sum(1 for s in scored if not s["should_trigger"] and s["score"] >= threshold)
        tn = sum(1 for s in scored if not s["should_trigger"] and s["score"] < threshold)
        acc = (tp + tn) / len(scored)
        precision = tp / (tp + fp) if tp + fp else 1.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        candidate = {
            "threshold": threshold, "tp": tp, "fn": fn, "fp": fp, "tn": tn,
            "accuracy": round(acc, 4), "precision": round(precision, 4),
            "recall": round(recall, 4), "f1": round(f1, 4),
        }
        if best is None or (candidate["f1"], candidate["accuracy"]) > (best["f1"], best["accuracy"]):
            best = candidate
    misclassified = [
        {
            "id": s["id"], "expected": s["should_trigger"], "score": s["score"],
            "query": s["query"], "suggested_keywords": s["missing"][:8],
        }
        for s in scored
        if (s["score"] >= best["threshold"]) != s["should_trigger"]
    ]
    return {"mode": "lexical", "metrics": best, "misclassified": misclassified, "scores": scored}


def evaluate_model(cases: list[dict], cmd: str) -> dict:
    argv = shlex.split(cmd)
    template = (
        "只回答 YES 或 NO。技能描述：{desc}\n"
        "用户语句：{query}\n"
        "该用户语句是否应触发此技能？"
    )
    desc = ""
    results = []
    for c in cases:
        prompt = template.format(desc=desc or "（未提供）", query=c["query"])
        proc = subprocess.run(argv, input=prompt, text=True, capture_output=True, timeout=60)
        answer = proc.stdout.strip().lower()
        predicted = answer.startswith("yes")
        results.append({"id": c["id"], "expected": c["should_trigger"], "predicted": predicted, "raw": answer[:40]})
    tp = sum(1 for r in results if r["expected"] and r["predicted"])
    fn = sum(1 for r in results if r["expected"] and not r["predicted"])
    fp = sum(1 for r in results if not r["expected"] and r["predicted"])
    tn = sum(1 for r in results if not r["expected"] and not r["predicted"])
    acc = (tp + tn) / len(results)
    precision = tp / (tp + fp) if tp + fp else 1.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "mode": "model", "model_cmd": cmd,
        "metrics": {"tp": tp, "fn": fn, "fp": fp, "tn": tn,
                    "accuracy": round(acc, 4), "precision": round(precision, 4),
                    "recall": round(recall, 4), "f1": round(f1, 4)},
        "misclassified": [r for r in results if r["expected"] != r["predicted"]],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--model-cmd", help="External CLI that reads a prompt from stdin and prints YES/NO")
    ap.add_argument("--baseline", type=Path, help="Previous --json report to compare accuracy/F1 against")
    ap.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = ap.parse_args()
    description = load_description(args.root)
    cases = json.loads((args.root / "evals" / "trigger-eval.json").read_text(encoding="utf-8"))["evals"]
    report = evaluate_model(cases, args.model_cmd) if args.model_cmd else evaluate_lexical(cases, description)
    report["case_count"] = len(cases)
    if args.baseline:
        base = json.loads(args.baseline.read_text(encoding="utf-8"))["metrics"]
        report["delta"] = {
            key: round(report["metrics"][key] - base[key], 4)
            for key in ("accuracy", "precision", "recall", "f1")
            if key in base and key in report["metrics"]
        }
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        m = report["metrics"]
        print(f"模式: {report['mode']} | 用例: {report['case_count']}")
        if "threshold" in m:
            print(f"最佳阈值: {m['threshold']:.2f}")
        print(f"准确率: {m['accuracy']:.1%} | 精确率: {m['precision']:.1%} | 召回率: {m['recall']:.1%} | F1: {m['f1']:.1%}")
        print(f"TP={m['tp']} FP={m['fp']} FN={m['fn']} TN={m['tn']} | 误判 {len(report['misclassified'])} 条")
        if "delta" in report:
            d = report["delta"]
            print("与基线差值: " + " | ".join(f"{k}={v:+.1%}" for k, v in d.items()))
        for item in report["misclassified"][:10]:
            kw = ", ".join(item.get("suggested_keywords", []))
            print(f"  #{item['id']} 期望={item['expected']} -> 实际差异 | {item['query'][:48]}" + (f" | 建议补词: {kw}" if kw else ""))
        if report["mode"] == "lexical":
            print("注：离线词面基线仅用于回归与描述关键词覆盖检查，模型真实触发率请用 --model-cmd 复测。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
