# 7 天学习路径

每天 30–45 分钟，用仓库里的真实资产练一遍，从「会抄」到「会写」再到「会审美」。

## Day 1 · 认识骨架

- 读 `SKILL.md` 的十层架构与五步工作流。
- 读 `references/frameworks.md`，把 CO-STAR / CRISPE / 五要素对照到十层。
- 练习：任选一个成品提示词（`python scripts/prompt_library.py --show P-V01`），标出它每一段属于哪一层。

## Day 2 · 词库与场景

- 浏览 `assets/lexicon/visual.md`、`styles.md`、`scenes.md`，各记 10 个顺手的词。
- 练习：给出「电商主图 / 小红书封面 / 悬疑短片」三个需求，各写 3 句核心提示词，标出画幅与场景要素。

## Day 3 · 生成一条完整视频提示词

- 读 `references/precision.md` 与 `references/video-anatomy.md`。
- 练习：按十层写一条 15 秒竖屏短片提示词，含接缝句、尾帧、声音与护航；跑 `python scripts/check_prompt.py` 直到 0 ERROR。

## Day 4 · 编辑与 AIGC 工作流

- 读 `assets/workflows/aigc-playbook.md` 的四段式（保留 → 改 → 目标 → 不能动）。
- 练习：写一条「换背景」「换色」「扩图」提示词，各指出最容易出错的一处；对照 `examples/04-art-direction.md` 的验收方式。

## Day 5 · 审美与设计品味

- 读 `references/art-direction.md` 与 `references/design-taste.md`，用 10 维评分卡给昨天的作品打分。
- 练习：从 `assets/prompt-library/aesthetic-presets.md` 选一套审美预设，替换主体与场景，产出 3 个不同情绪版本。

## Day 6 · 系统提示词与评测

- 读 `references/context-and-contracts.md` 与 `references/failure-recovery.md`。
- 练习：写一条带输出契约、停止条件与数据隔离的系统提示词；在 `evals/evals.json` 里为它加一条断言并跑 `python scripts/eval_quality.py`。

## Day 7 · 做一次完整交付

- 从 `assets/templates/moodboard.md` 与 `design-md.md` 出发，为一个小品牌写「审美简报 + DESIGN.md + 主视觉提示词 + 海报提示词」。
- 跑全套校验：`check_prompt.py`、`eval_quality.py`、`validate_skill.py --strict`。
- 把本次发现的翻车点写回 `evals/`，下一位使用者就不用再踩。

## 每日小练习（任选）

- **拆图**：找一张好图，按 `references/art-direction.md` 的 12 维拆成 60 字风格锚。
- **删词**：把昨天写的提示词删掉 30% 字数，看是否更聚焦。
- **翻车归因**：把一次失败生成按「哪一层错了」写一句话，再只改那一层重试。
