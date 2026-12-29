# 常见问题（FAQ）

## 它到底是什么？
一个开源的 **Agent 技能包（Skill）**：用 Markdown 写下「怎么把需求写成好提示词」的方法，再配上词库、成品库、模板和校验脚本。它不生成图片/视频，不调用任何模型 API，不花钱。

## 和网上的「Prompt 合集」有什么区别？
合集给你的是「鱼」，这里同时给「鱼、渔具和验鱼标准」：
- 方法论（十层架构、按层归因、AIGC 四段式）；
- 审美体系（原则、构图、色板、字体、10 维评分卡、去套路清单）；
- 144 条成品提示词 + 30 张模式卡 + 11 份词库，全部过质量门禁；
- 零依赖脚本：门禁、评测、断言、检索。

## 不装 Agent 能用吗？
能。直接用 `python scripts/prompt_library.py --show P-V05` 取成品，用 `python scripts/check_prompt.py` 检查自己写的提示词，或把 `assets/` 当手册翻。

## 支持哪些模型与 Agent？
提示词写作方法是通用的，模型适配见 `references/model-playbooks.md`（Veo / Sora / Kling / Seedance / Hailuo / Runway / Wan、Midjourney / Flux / SD / GPT-image 等）。Agent 侧支持任何读取 `SKILL.md` 的工具（Claude Code、Codex、Cursor、WorkBuddy、OpenCode 等）。

## 能保证生成结果吗？
不能，也不承诺。提示词提高的是命中率与一致性；模型本身的能力边界（多人、手部、长文字、品牌复刻、跨图一致）在 README 与 `references/model-playbooks.md` 里都如实写了。

## 审美评分卡怎么用？
按 `assets/lexicon/aesthetics.md` 的 10 维（焦点、层次、色彩、光线、构图、留白、质感、风格一致、情绪、完成度）各打 0–2 分。≥16 分再交付；12–15 分修低分维度；<12 分先重做构图与光线。

## 有隐私风险吗？
脚本只用标准库、不联网（可选 `--model-cmd` 除外），不读取用户目录。仓库自带隐私扫描（邮箱/手机/令牌/私钥等 0 命中）。使用时不要把真实凭据与个人信息写进提示词。

## 提示词可以商用吗？
本项目代码与文档采用 MIT 许可；但生成内容是否可商用取决于所用模型的服务条款、素材授权与当地法律（见 `references/safety-compliance.md`）。

## 为什么主要是中文？
核心用户与交付场景以中文为主。英文 README 已有，英文版完整文档与词库在路线图中；欢迎 PR 翻译或补充英文条目。

## 怎么参与？
见 [CONTRIBUTING.md](CONTRIBUTING.md)：可提交成品提示词、纠错、补充画风/色板、补充测试或断言。也可以从 [ROADMAP.md](ROADMAP.md) 认领一项。
