#!/usr/bin/env python3
"""Build (or verify) the root index.json catalog for the skill package.

Usage:
    python scripts/build_index.py            # write index.json
    python scripts/build_index.py --check    # exit 1 if index.json is stale
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prompt_library  # noqa: E402


def build(root: Path) -> dict:
    version = json.loads((root / "plugin.json").read_text(encoding="utf-8")).get("version", "")
    prompts = [
        {
            "id": e["id"], "title": e["title"], "category": e["category"],
            "tags": e["标签"], "models": e["模型"], "file": e["file"],
        }
        for e in prompt_library.load_entries()
    ]
    patterns = [
        {
            "id": p["id"], "title": p["title"], "category": p["category"],
            "purpose": p["用途"], "file": p["file"],
        }
        for p in prompt_library.load_patterns()
    ]
    lexicons = []
    for path in sorted((root / "assets" / "lexicon").glob("*.md")):
        first = path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        lexicons.append({"name": path.stem, "title": first, "path": str(path.relative_to(root)).replace("\\", "/")})
    workflows = [
        {"name": p.stem, "path": str(p.relative_to(root)).replace("\\", "/")}
        for p in sorted((root / "assets" / "workflows").glob("*.md"))
    ]
    templates = sorted(str(p.relative_to(root)).replace("\\", "/") for p in (root / "assets" / "templates").glob("*.md"))
    examples = sorted(str(p.relative_to(root)).replace("\\", "/") for p in (root / "examples").glob("*.md"))
    scripts = sorted(p.name for p in (root / "scripts").glob("*.py"))
    return {
        "generator": "scripts/build_index.py (do not edit by hand)",
        "name": "prompt-architect",
        "version": version,
        "spec": "agentskills.io/specification",
        "counts": {
            "prompts": len(prompts), "patterns": len(patterns), "lexicons": len(lexicons),
            "workflows": len(workflows), "templates": len(templates), "examples": len(examples), "scripts": len(scripts),
        },
        "lexicons": lexicons,
        "workflows": workflows,
        "templates": templates,
        "examples": examples,
        "scripts": scripts,
        "patterns": patterns,
        "prompts": prompts,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    data = build(args.root)
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    target = args.root / "index.json"
    if args.check:
        current = target.read_text(encoding="utf-8") if target.is_file() else ""
        if current != text:
            print("index.json 已过期，请运行 python scripts/build_index.py 重新生成")
            return 1
        print(f"index.json 已是最新：{data['counts']}")
        return 0
    target.write_text(text, encoding="utf-8")
    print(f"已生成 index.json：{data['counts']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
