# Prompt Architect

**Turn a vague creative brief into a director-grade prompt you can actually use — and that actually looks good.**

[简体中文](README.md) | English

![version](https://img.shields.io/badge/version-1.12.0-0B0D10?style=flat-square)
![license](https://img.shields.io/badge/license-MIT-B6FF3C?style=flat-square)
![spec](https://img.shields.io/badge/Agent%20Skills-spec%20aligned-0B0D10?style=flat-square)
![prompts](https://img.shields.io/badge/prompts-200-B6FF3C?style=flat-square)

## What is this?

**Prompt Architect is an open-source Agent Skill** — not an image or video model. It turns intent into structured, model-ready prompts for video generation, image generation, long-form writing, and system prompts, bundling the **methodology, aesthetics, vocabularies, ready-to-copy prompts, and deterministic checks** in one package.

Install it into any agent that reads `SKILL.md` (Claude Code, Codex, Cursor, WorkBuddy, OpenCode…), or just use it as a handbook and copy from it.

## What it solves

| Pain | Prompt Architect's answer |
|---|---|
| Prompts read like wishes (adjective soup) | **Ten-layer architecture**: lock invariants first (style, palette, character, space), then beats, then guardrails |
| Fixing one line breaks three others | **Layer attribution**: diagnose which layer failed and change only that layer |
| Outputs look cheap or "AI-ish" | **Aesthetic system**: 10-dimension scorecard (ship at ≥16/20), 12 aesthetic presets, anti-cliché checklist, design-taste review |

## Quick look

**Before**

```text
Make a coffee poster, premium feel, cinematic lighting, ultra HD, full of atmosphere
```

**After** (P-S01 Quiet Luxury preset, excerpt)

```text
A handmade ceramic cup on a dark walnut table, a sprig of dried eucalyptus beside it.
Palette: warm cream (#E8E2D5) dominant, tobacco brown and ink black secondary; bronze-gold only as a tiny accent; low saturation.
Light: soft side window light from the left, shadows keep detail, one clean rim light along the cup.
Composition: subject on the right third; left 40% is plain dark negative space for the title; 85mm macro, shallow depth of field.
Avoid: saturated promo colors, neon, plastic highlights, centered clutter, extra text.
```

## Highlights

- **Methodology** — ten-layer architecture, three entry modes (inspiration / intent / upgrade), five-step workflow, framework mapping (RTF, CO-STAR, CRISPE, five elements, timeline formula).
- **Aesthetics & design taste** — 24 compositions, 30 named palettes, typography guide, 10-dimension scorecard, 12 aesthetic presets, anti-cliché list, `DESIGN.md` template.
- **Vocabularies** — 11 bilingual (ZH/EN) lexicons: 100+ art styles, 10 AIGC delivery scenarios, visual / audio / narrative / anti-pattern word swaps.
- **Ready to use** — **200** copy-paste prompts, **40** pattern cards, 8 fill-in templates, **22** AIGC workflows (inpainting, outpainting, recolor, outfit swap, restoration, multi-image consistency, image-to-video…).
- **Tooling** — prompt quality gate, skill validator, trigger evals, quality assertions, library search, generated catalog: all zero-dependency Python stdlib.
- **Engineering** — agent-neutral, aligned with the public Agent Skills spec, installable across agents, MIT licensed.

## Try it in 30 seconds

```bash
python scripts/prompt_library.py --list      # browse 144 ready prompts
python scripts/prompt_library.py --show P-V05
python scripts/check_prompt.py my_prompt.md  # mechanical quality gate
python scripts/validate_skill.py --strict    # structure / links / privacy / spec
python scripts/eval_quality.py               # 16 quality assertions
```

## Install as a skill

- **Claude Code**: `/plugin marketplace add wjj-cyber/prompt-architect` then `/plugin install prompt-architect`
- **Codex**: `codex plugin marketplace add wjj-cyber/prompt-architect` then `codex plugin add prompt-architect`
- **Other SKILL.md agents**: `npx skills add wjj-cyber/prompt-architect`
- **Manual**: drop this folder into `skills/prompt-architect/` with `SKILL.md` at its root

See [LEARNING-PATH.md](LEARNING-PATH.md) for a 7-day path, [FAQ.md](FAQ.md) for common questions, and [CHANGELOG.md](CHANGELOG.md) for history. Full documentation is currently in Chinese; English docs expansion is on the [ROADMAP](ROADMAP.md).

## License

[MIT](LICENSE).
