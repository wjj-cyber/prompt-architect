# AGENTS.md — Prompt Architect

This directory is an agent-neutral skill package. Read [SKILL.md](SKILL.md) first when a request involves writing, rewriting, reviewing, or evaluating a prompt (video, image, long-form, report, or system prompt).

## Fast path

1. Classify the request: A no idea / B text only / C has reference.
2. Follow the shared spine: 立宪 (invariants) → 节拍 (generation units) → 护航 (negative constraints) → 自检.
3. Pick a fill-in skeleton from `assets/templates/` when useful.
4. Run `python scripts/check_prompt.py <file>` for mechanical checks, then walk `references/selfcheck.md` for semantic checks.

## Verification

```bash
python scripts/validate_skill.py
python scripts/eval_trigger.py
python -m unittest discover -s tests -v
```

No agent-specific tool names appear in the methodology files; bundled scripts use the Python 3 standard library only.
