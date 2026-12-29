#!/usr/bin/env python3
"""Browse and search the bundled prompt library and lexicons.

Usage:
    python scripts/prompt_library.py --list
    python scripts/prompt_library.py --tag 雨夜
    python scripts/prompt_library.py --query 循环终帧
    python scripts/prompt_library.py --show P-V05
    python scripts/prompt_library.py --random
    python scripts/prompt_library.py --lexicon visual --keyword 逆光
    python scripts/prompt_library.py --patterns
    python scripts/prompt_library.py --pattern PAT-A01
    python scripts/prompt_library.py --list --json
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "assets" / "prompt-library"
LEX = ROOT / "assets" / "lexicon"
ENTRY_RE = re.compile(r"^## (P-[A-Z]+\d+)\s*·\s*(.+?)\s*$", re.M)
FENCE_RE = re.compile(r"```[^\n]*\n(.*?)\n```", re.S)


def load_entries() -> list[dict]:
    entries = []
    for path in sorted(LIB.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        matches = list(ENTRY_RE.finditer(text))
        for idx, m in enumerate(matches):
            start = m.end()
            end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
            body = text[start:end]
            meta = dict(re.findall(r"(?m)^-\s*(适用|标签|模型|适配要点)：(.+?)\s*$", body))
            fence = FENCE_RE.search(body)
            entries.append({
                "id": m.group(1),
                "title": m.group(2),
                "category": path.stem,
                "适用": meta.get("适用", ""),
                "标签": [t.strip() for t in meta.get("标签", "").split(",") if t.strip()],
                "模型": meta.get("模型", ""),
                "适配要点": meta.get("适配要点", ""),
                "prompt": fence.group(1).strip() if fence else "",
                "file": f"assets/prompt-library/{path.name}",
            })
    return entries


MODEL_ALIASES = {
    "mj": ["midjourney", "mj"], "midjourney": ["midjourney", "mj"],
    "sd": ["sdxl", "stable diffusion", "sd"], "sdxl": ["sdxl", "stable diffusion", "sd"],
    "flux": ["flux"], "veo": ["veo"], "sora": ["sora"],
    "kling": ["kling", "可灵"], "可灵": ["kling", "可灵"],
    "seedance": ["seedance"], "seedream": ["seedream", "即梦"], "即梦": ["seedream", "即梦"],
    "runway": ["runway"], "wan": ["wan", "万相", "通义"], "万相": ["wan", "万相", "通义"],
    "hailuo": ["hailuo", "minimax", "海螺"], "海螺": ["hailuo", "minimax", "海螺"],
    "gpt-image": ["gpt-image", "gpt image"], "nano-banana": ["nano banana"], "nano": ["nano banana"],
    "ideogram": ["ideogram"], "recraft": ["recraft"], "vidu": ["vidu"], "pixverse": ["pixverse"],
    "luma": ["luma"], "pika": ["pika"], "firefly": ["firefly"], "kontext": ["kontext", "flux"],
    "即梦seedream": ["seedream", "即梦"],
}


def model_matches(model_field: str, query: str) -> bool:
    q = query.strip().lower()
    keys = MODEL_ALIASES.get(q, [q])
    field = model_field.lower()
    return any(k in field for k in keys)


def load_by_id(pid: str) -> dict | None:
    return next((e for e in load_entries() if e["id"].lower() == pid.lower()), None)


def show(entry: dict) -> None:
    print(f"# {entry['id']} · {entry['title']}")
    print(f"适用：{entry['适用']} | 标签：{', '.join(entry['标签'])} | 模型：{entry['模型']}")
    print()
    print(entry["prompt"])
    print()
    tail = entry.get("适配要点", "")
    if tail:
        print(f"适配要点：{tail}")


def lexicon_query(name: str, keyword: str | None) -> None:
    path = LEX / f"{name}.md"
    if not path.is_file():
        available = ", ".join(p.stem for p in sorted(LEX.glob("*.md")))
        print(f"未找到词库 {name}；可用：{available}", file=sys.stderr)
        raise SystemExit(2)
    lines = path.read_text(encoding="utf-8").splitlines()
    if keyword:
        k = keyword.lower()
        kept = [ln for ln in lines if k in ln.lower() or ln.startswith("#")]
        # keep section headers only when they precede a match
        out = []
        for i, ln in enumerate(kept):
            if ln.startswith("#"):
                if i + 1 < len(kept) and not kept[i + 1].startswith("#"):
                    out.append(ln)
            else:
                out.append(ln)
        print("\n".join(out) if out else "无匹配词条")
    else:
        print(path.read_text(encoding="utf-8"))


def load_patterns() -> list[dict]:
    out = []
    for path in sorted((ROOT / "assets" / "patterns").rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        fm = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
        if not fm:
            continue
        meta = dict(re.findall(r"(?m)^(id|category|name):\s*(.+?)\s*$", fm.group(1)))
        purpose = re.search(r"\*\*用途\*\*：(.+)", text)
        template = FENCE_RE.search(text)
        out.append({
            "id": meta.get("id", ""), "category": meta.get("category", ""),
            "title": meta.get("name", ""), "用途": purpose.group(1) if purpose else "",
            "template": template.group(1).strip() if template else "",
            "file": str(path.relative_to(ROOT)).replace("\\", "/"),
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--list", action="store_true", help="List all prompts (default)")
    ap.add_argument("--patterns", action="store_true", help="List pattern cards")
    ap.add_argument("--pattern", metavar="ID", help="Show one pattern card by ID")
    ap.add_argument("--category")
    ap.add_argument("--tag", help="Filter by tag")
    ap.add_argument("--model", help="Filter by target model (e.g. kling, veo, midjourney, flux, 即梦)")
    ap.add_argument("--models", action="store_true", help="Show model coverage stats")
    ap.add_argument("--query", help="Search title, tags and prompt text")
    ap.add_argument("--show", metavar="ID", help="Show one prompt by ID")
    ap.add_argument("--random", action="store_true", help="Show a random prompt")
    ap.add_argument("--lexicon", metavar="NAME", help="Show a lexicon file")
    ap.add_argument("--keyword", help="Filter lexicon rows by keyword")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.lexicon:
        lexicon_query(args.lexicon, args.keyword)
        return 0

    patterns = load_patterns()
    if args.patterns:
        if args.json:
            print(json.dumps([{k: v for k, v in p.items() if k != "template"} for p in patterns], ensure_ascii=False, indent=2))
        else:
            print(f"模式卡片共 {len(patterns)} 张")
            for p in patterns:
                print(f"  {p['id']:<10} {p['title']:<24} [{p['category']}] {p['用途']}")
            print("用 --pattern <ID> 查看全文与可复制模板。")
        return 0
    if args.pattern:
        chosen = next((p for p in patterns if p["id"].lower() == args.pattern.lower()), None)
        if chosen is None:
            print(f"未找到模式卡 {args.pattern}", file=sys.stderr)
            return 2
        if args.json:
            print(json.dumps(chosen, ensure_ascii=False, indent=2))
        else:
            text = (ROOT / chosen["file"]).read_text(encoding="utf-8")
            print(text)
        return 0

    entries = load_entries()
    if args.models:
        counts: dict[str, int] = {}
        for e in entries:
            for token in e["模型"].split("/"):
                t = token.strip()
                if t:
                    counts[t] = counts.get(t, 0) + 1
        if args.json:
            print(json.dumps(counts, ensure_ascii=False, indent=2))
        else:
            print(f"模型覆盖（共 {len(entries)} 条提示词，按「模型」字段统计）：")
            for name, cnt in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
                print(f"  {name:<28} {cnt:>3} 条")
            print("用 --model <名称> 过滤，如 --model kling / --model midjourney / --model 即梦。")
        return 0
    if args.show or args.random:
        chosen = next((e for e in entries if e["id"].lower() == (args.show or "").lower()), None) if args.show else random.choice(entries)
        if chosen is None:
            print(f"未找到提示词 {args.show}", file=sys.stderr)
            return 2
        if args.json:
            print(json.dumps(chosen, ensure_ascii=False, indent=2))
        else:
            show(chosen)
        return 0

    filtered = entries
    if args.category:
        filtered = [e for e in filtered if e["category"] == args.category]
    if args.tag:
        t = args.tag.lower()
        filtered = [e for e in filtered if any(t in tag.lower() for tag in e["标签"])]
    if args.model:
        filtered = [e for e in filtered if model_matches(e["模型"], args.model)]
    if args.query:
        q = args.query.lower()
        filtered = [e for e in filtered if q in (e["title"] + " ".join(e["标签"]) + e["prompt"]).lower()]

    if args.json:
        print(json.dumps([{k: v for k, v in e.items() if k != "prompt"} for e in filtered], ensure_ascii=False, indent=2))
    else:
        print(f"共 {len(filtered)} 条（库内总计 {len(entries)} 条）")
        for e in filtered:
            print(f"  {e['id']:<8} {e['title']:<28} [{e['category']}] {', '.join(e['标签'])}")
        print("用 --show <ID> 查看全文，--lexicon <名称> 查词库。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
