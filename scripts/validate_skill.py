#!/usr/bin/env python3
"""Validate the prompt-architect skill package: structure, links, evals, privacy.

Usage:
    python scripts/validate_skill.py [skill_root]

Exit code 0 = all checks passed; 1 = one or more errors.
Standard library only, no third-party dependencies.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DATA_SUFFIXES = {".md", ".json", ".yml", ".yaml", ".txt"}
SKIP_DIRS = {".git", "__pycache__", ".venv", "node_modules"}

PRIVACY_PATTERNS = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "phone_cn": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)"),
    "token": re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}"),
    "private_key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "local_user_path": re.compile(r"[A-Za-z]:[\\/]Users[\\/][A-Za-z0-9._ -]+|/Users/[A-Za-z0-9._ -]+"),
    "credential_url": re.compile(r"https?://[^/\s:@]+:[^/\s@]+@"),
    "secret_assignment": re.compile(r"(?i)\b(password|passwd|api_key|access_token|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{8,}"),
}

# noreply addresses are intentionally public commit identities, not personal data
ALLOWED_EMAIL_SUFFIX = "@users.noreply.github.com"


def iter_files(root: Path):
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        yield path


def check_frontmatter(root: Path, errors: list[str], warnings: list[str], expect_name: str | None = None) -> None:
    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        errors.append("缺少 SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        errors.append("SKILL.md 缺少 YAML frontmatter")
        return
    fm = m.group(1)
    name = re.search(r"(?m)^name:\s*(.+?)\s*$", fm)
    desc = re.search(r"(?m)^description:\s*(.+?)\s*$", fm)
    if not name:
        errors.append("frontmatter 缺少 name")
    elif name.group(1).strip().strip('"\'') != (expect_name or root.name):
        errors.append(f"frontmatter name ({name.group(1)}) 与期望目录名 ({expect_name or root.name}) 不一致")
    if not desc:
        errors.append("frontmatter 缺少 description")
    else:
        d = desc.group(1).strip().strip('"\'')
        if len(d) < 40:
            errors.append("description 过短（<40 字符），触发判定会不稳定")
        elif len(d) > 2400:
            warnings.append("description 过长（>2400 字符），可能拖慢元数据加载")
    if not re.search(r"(?m)^agent_created:\s*true\s*$", fm):
        warnings.append("建议 frontmatter 增加 agent_created: true（WorkBuddy 可管理性）")
    body = text[m.end():]
    if len(body.split()) > 5000:
        warnings.append("SKILL.md 正文超过 5000 词，建议按渐进披露原则下沉到 references/")


def check_links(root: Path, errors: list[str]) -> int:
    link_re = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
    checked = 0
    for path in iter_files(root):
        if path.suffix.lower() not in {".md", ".yml", ".yaml"}:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for target in link_re.findall(text):
            target = target.strip().strip('"\'')
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            checked += 1
            resolved = (path.parent / clean).resolve()
            if not resolved.exists():
                errors.append(f"断链：{path.relative_to(root)} -> {target}")
    return checked


def check_evals(root: Path, errors: list[str]) -> int:
    eval_file = root / "evals" / "trigger-eval.json"
    if not eval_file.is_file():
        errors.append("缺少 evals/trigger-eval.json")
        return 0
    try:
        data = json.loads(eval_file.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError) as exc:
        errors.append(f"evals/trigger-eval.json 解析失败：{exc}")
        return 0
    cases = data.get("evals")
    if not isinstance(cases, list) or not cases:
        errors.append("evals 字段必须是非空数组")
        return 0
    ids = set()
    positives = 0
    negatives = 0
    for idx, case in enumerate(cases):
        if not isinstance(case, dict):
            errors.append(f"evals[{idx}] 不是对象")
            continue
        cid = case.get("id")
        if cid in ids:
            errors.append(f"evals 中 id 重复：{cid}")
        ids.add(cid)
        if not isinstance(case.get("query"), str) or not case["query"].strip():
            errors.append(f"evals[{idx}] 缺少 query")
        if not isinstance(case.get("should_trigger"), bool):
            errors.append(f"evals[{idx}] should_trigger 必须是布尔值")
        else:
            positives += int(case["should_trigger"])
            negatives += int(not case["should_trigger"])
    if not positives or not negatives:
        errors.append("evals 需要同时包含正例与干扰项")
    return len(cases)


def check_privacy(root: Path, errors: list[str], warnings: list[str]) -> int:
    hits = 0
    for path in iter_files(root):
        if path.suffix.lower() not in DATA_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for label, pattern in PRIVACY_PATTERNS.items():
            for match in pattern.finditer(text):
                value = match.group(0)
                if label == "email" and value.lower().endswith(ALLOWED_EMAIL_SUFFIX):
                    continue
                hits += 1
                line = text.count("\n", 0, match.start()) + 1
                errors.append(
                    f"疑似隐私/凭据泄露：{path.relative_to(root)}:{line} [{label}] "
                    f"（已脱敏，长度 {len(value)}）"
                )
    if hits == 0:
        warnings.append("隐私扫描：0 命中（仅覆盖内容文件，不含脚本正则定义）")
    return hits


AGENT_SPECIFIC = re.compile(r"WorkBuddy|Claude Code|Codex|Cursor|Gemini CLI|Copilot", re.I)
SPEC_NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def check_spec_conformance(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Check SKILL.md against the public Agent Skills specification (agentskills.io)."""
    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        return
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return
    fm = m.group(1)
    top = {}
    for line in fm.splitlines():
        if line and not line.startswith((" ", "\t")) and ":" in line:
            k, v = line.split(":", 1)
            top[k.strip()] = v.strip().strip('"\'')
    name = top.get("name", "")
    if len(name) > 64 or not SPEC_NAME_RE.match(name):
        errors.append(f"spec: name 不合规（1–64 位小写字母/数字/连字符，且不可首尾为连字符）：{name!r}")
    desc = top.get("description", "")
    if not desc:
        errors.append("spec: description 不能为空")
    elif len(desc) > 1024:
        errors.append(f"spec: description 超过 1024 字符（当前 {len(desc)}）")
    comp = top.get("compatibility", "")
    if comp and len(comp) > 500:
        errors.append("spec: compatibility 超过 500 字符")
    lic = top.get("license")
    if lic is not None and not lic:
        errors.append("spec: license 不能为空字符串")
    if "metadata" in top:
        if top["metadata"]:
            errors.append("spec: metadata 应为缩进映射（key: value），而不是行内值")
        else:
            values = re.findall(r"(?m)^\s{2,}([A-Za-z0-9_.-]+):\s*(.*)$", fm)
            if not values:
                errors.append("spec: metadata 映射为空")
            for k, v in values:
                if not v.strip() or v.strip().startswith(("[", "{")):
                    errors.append(f"spec: metadata.{k} 应为字符串值")
    body_lines = len(text[m.end():].splitlines())
    if body_lines > 500:
        warnings.append(f"spec: SKILL.md 正文 {body_lines} 行，官方建议保持在 500 行以内")
    for target in re.findall(r"\]\(([^)]+)\)", text):
        clean = target.split("#", 1)[0]
        if clean.startswith(("http", "mailto:", "#")) or not clean:
            continue
        if len([p for p in clean.replace("\\", "/").split("/") if p]) > 3:
            warnings.append(f"spec: SKILL.md 引用了四层及以上路径（{clean}），建议压缩引用层级")


def check_index_sync(root: Path, errors: list[str]) -> None:
    index_path = root / "index.json"
    if not index_path.is_file():
        errors.append("strict: 缺少 index.json，请运行 python scripts/build_index.py")
        return
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import build_index  # noqa: E402
    expected = json.dumps(build_index.build(root), ensure_ascii=False, indent=2) + "\n"
    if index_path.read_text(encoding="utf-8") != expected:
        errors.append("strict: index.json 与当前内容不一致，请运行 python scripts/build_index.py")


def check_strict(root: Path, errors: list[str], warnings: list[str]) -> None:
    """Check manifest version consistency and agent-neutral methodology files."""
    versions: dict[str, str] = {}
    for rel in ("plugin.json", ".claude-plugin/plugin.json", "CITATION.cff"):
        path = root / rel
        if not path.is_file():
            warnings.append(f"strict: 建议补充 {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        if rel.endswith(".json"):
            value = json.loads(text).get("version")
        else:
            m = re.search(r"(?m)^version:\s*(.+?)\s*$", text)
            value = m.group(1) if m else None
        if value:
            versions[rel] = str(value).strip().strip('"\'')
    if len(set(versions.values())) > 1:
        errors.append(f"strict: 清单版本不一致 {versions}")
    methodology = [root / "SKILL.md"]
    for sub in ("references", "assets/templates"):
        methodology.extend(sorted((root / sub).glob("*.md")) if (root / sub).is_dir() else [])
    for path in methodology:
        if not path.is_file():
            continue
        for match in AGENT_SPECIFIC.finditer(path.read_text(encoding="utf-8", errors="replace")):
            errors.append(f"strict: 方法论文件含特定 Agent 名称：{path.relative_to(root)} ({match.group(0)})")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--expect-name", help="Expected skill name; defaults to the root directory name")
    ap.add_argument("--strict", action="store_true", help="Also check manifest versions and agent-neutral wording")
    args = ap.parse_args()
    root = args.root.resolve()
    errors: list[str] = []
    warnings: list[str] = []
    check_frontmatter(root, errors, warnings, expect_name=args.expect_name)
    links = check_links(root, errors)
    cases = check_evals(root, errors)
    check_privacy(root, errors, warnings)
    check_spec_conformance(root, errors, warnings)
    if args.strict:
        check_strict(root, errors, warnings)
        check_index_sync(root, errors)
    for f in ("README.md", "LICENSE"):
        if not (root / f).is_file():
            warnings.append(f"建议补充 {f}")
    print(f"Skill: {root.name}")
    print(f"  链接检查: {links} 条 | 评测用例: {cases} 条 | 隐私命中: {len([e for e in errors if '泄露' in e])}")
    for w in warnings:
        print(f"  [提示] {w}")
    if errors:
        print("  错误：")
        for e in errors:
            print(f"    - {e}")
        return 1
    print("  结果: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
