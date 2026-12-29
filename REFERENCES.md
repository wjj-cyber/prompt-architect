# 开源项目参考与致谢

本项目在工程结构与审美体系上参考了以下 GitHub 开源项目（星数为 2026-12-29 检索时的公开数据）。未复制其文案或代码，只借鉴结构、分类与工程实践。

| 项目 | Stars | 许可 | 借鉴点 |
|---|---:|---|---|
| [Trystan-SA/product-engineer-skills](https://github.com/Trystan-SA/product-engineer-skills) | 2.1k | MIT | 多 Agent 安装说明、可移植 manifest（`plugin.json`）、「按问法导航」映射表、Agent 中立正文、标准库脚本 + 单测 |
| [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | 81k | MIT | 体系化分层文档、`CITATION.cff`、示例与教程并置 |
| [f/prompts.chat](https://github.com/f/prompts.chat) | 182k | — | 社区提示词共享与「需求 → 可直接复制的成品」呈现方式 |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42.5k | MIT | `AGENTS.md` 入口、`.schemas/`、治理文件（`SECURITY.md` / `CODE_OF_CONDUCT.md` / `.editorconfig`） |
| [langfuse/langfuse](https://github.com/langfuse/langfuse) | 39.2k | — | 评测回归与版本化的工程思路（对应 `--baseline` 对比） |
| [itsthecsguy/ratchet](https://github.com/itsthecsguy/ratchet) | 618 | MIT | 把 SKILL.md 约束变成确定性 lint 规则、pre-commit 钩子 |
| [agent-sh/agnix](https://github.com/agent-sh/agnix) | 534 | Apache-2.0 | SKILL.md 校验与自动修复的设计方向 |
| [sno-ai/mda](https://github.com/sno-ai/mda) | 619 | Apache-2.0 | 单一来源多目标分发（SKILL.md / AGENTS.md）与 Schema 校验理念 |
| [freestylefly/awesome-gpt-image-2](https://github.com/freestylefly/awesome-gpt-image-2) | 37k | MIT | 「Prompt as Code」案例库：完整提示词 + 生成记录 + 可复用模板 |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 148.5k | MIT | 把品牌视觉规则沉淀成 `DESIGN.md`：色彩角色、字体层级、间距、组件与动效规范 |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 134.9k | MIT | 设计品味清单：单一主导、三秒开场、去模板套路、从材质与光取色 |
| [bergside/awesome-design-skills](https://github.com/bergside/awesome-design-skills) | 4.2k | MIT | 设计风格分类法（极简 / 编辑风 / 新粗野 / 玻璃拟态 / 陶土色等） |
| [goabstract/Awesome-Design-Tools](https://github.com/goabstract/Awesome-Design-Tools) | 42.4k | MIT | 设计工具与资源脉络 |
| [catppuccin/catppuccin](https://github.com/catppuccin/catppuccin) / [nordtheme/nord](https://github.com/nordtheme/nord) | 20.1k / 6.9k | MIT | 低饱和配色体系的命名与色阶组织方式 |
| [anthropics/skills](https://github.com/anthropics/skills) | 213k | — | 官方 Agent Skills 仓库：目录约定、模板、`agentskills.io/specification` 规范入口 |
| [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | 79k | MIT | 官方指南与示例的章节组织方式 |
| [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | 57k | MIT | 配方式案例结构（场景 → 代码 → 要点） |
| [anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) | 41k | — | 互动教程的章节节奏与练习设计（对应 `LEARNING-PATH.md`） |
| [openai/skills](https://github.com/openai/skills) | 31k | — | 技能目录的 `.curated` / `.system` 分层与目录组织 |
| [google/skills](https://github.com/google/skills) | 28k | Apache-2.0 | 机器可读 `index.json` 目录（生成器 + 条目 schema，对应 `scripts/build_index.py`） |
| [google-gemini/cookbook](https://github.com/google-gemini/cookbook) | 18k | Apache-2.0 | Gemini 官方示例与指南结构 |
| [meta-llama/llama-cookbook](https://github.com/meta-llama/llama-cookbook) | 18.6k | MIT | 模型使用配方与场景索引 |
| [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 126k | MIT | 课程化学习路径与练习设计 |
| [xai-org/grok-prompts](https://github.com/xai-org/grok-prompts) | 4.8k | AGPL-3.0 | 官方系统提示的模板化组织方式 |

## 已落地到本项目

- `plugin.json` 与 `.claude-plugin/` 可移植清单 + 多 Agent 安装命令
- `AGENTS.md` 精简入口 + Agent 中立正文
- `examples/` 端到端案例库（需求 → 成品提示词 → 门禁核对）
- `SECURITY.md` / `CODE_OF_CONDUCT.md` / `CITATION.cff` / `.editorconfig` / `.pre-commit-config.yaml`
- `eval_trigger.py --baseline` 评测回归对比、`validate_skill.py --strict` 清单与中立性检查
- 审美体系：`assets/lexicon/aesthetics.md` / `palettes.md` / `compositions.md` / `typography.md` / `design-cliches.md`，`references/art-direction.md` / `design-taste.md`，`assets/templates/moodboard.md` / `design-md.md`
