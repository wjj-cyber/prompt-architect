# 提示词架构师 · Prompt Architect

> 先立宪，再演戏。

把创作需求写成**导演级、制作级**的提示词，并陪用户把灵感聊出来。这是一份 Agent 中立的 Skill 包，核心是「十层架构」与「先锁不变量、再写变化」的方法论，内置**审美与设计品味体系（构图/色板/字体排版/去套路清单/10 维评分卡）、画风与场景词库、30 张模式卡片、144 条可直接复制的成品提示词、AIGC 工作流手册**，以及填空模板与确定性质量门禁。

## 按问法找入口

| 用户怎么说 | 入口 / 资源 | 得到什么 |
|---|---|---|
| 「不知道拍什么」「帮我出个创意」 | A 灵感模式 + `references/creative-partner.md` | 3+1 个方向（3 稳妥 + 1 大胆） |
| 「帮我写个 15 秒视频提示词」 | B 意图模式 + `assets/templates/video.md` | 问清关键参数就给可生成草稿 |
| 「图手崩了 / 视频糊 / 风格不对，帮我改」 | C 升级模式 + `references/precision.md` | 提取 DNA、只改对应层 |
| 「帮我看看这段 prompt 写得怎么样」 | `scripts/check_prompt.py` + `references/selfcheck.md` | 机械门禁报告 + 语义自检清单 |
| 「换到 Midjourney / 系统提示词怎么写」 | `references/cross-media.md` | 层名映射与媒介模板 |

最终统一汇入：**立宪（不变量）→ 节拍（生成单元）→ 护航（负面词）→ 自检**。覆盖视频/动画、图像/海报、LLM 系统提示词、长文/小说、报告/文案。

## 十层架构

| 层 | 名称 | 管什么 |
|---|---|---|
| L0 | 锚点 Anchor | 参考图/首帧/范文/数据源 |
| L1 | 定义 Definition | 时长、类型、基调、时空统一律 |
| L2 | 语言 Language | 媒介、技法、造型语言、语汇、法则 |
| L3 | 感官 Sensory | 色彩、材质、光线、字体、声音质感 |
| L4 | 主体 Subject | 角色/物件的身份、道具、弧线、连续性 |
| L5 | 结构 Structure | 镜头语言 / 叙事结构 |
| L6 | 节拍 Beats | 时间轴/场景节拍，每段 = 一个生成单元 |
| L7 | 变化 Change | 唯一允许变化的地方 |
| L8 | 声音 Sound | 音乐、音效、语气、旁白、静默设计 |
| L9 | 护航 Guardrails | 负面词、硬约束、自检 |

前七层是宪法，L7 是唯一变量，L8–L9 负责护航。顺序不能反。

## 安装

支持任何读取 `SKILL.md` 的 Agent；`AGENTS.md` 提供精简入口。

- **Claude Code**：`/plugin marketplace add wjj-cyber/prompt-architect` 后 `/plugin install prompt-architect`
- **Codex**：`codex plugin marketplace add wjj-cyber/prompt-architect` 后 `codex plugin add prompt-architect`
- **通用 `SKILL.md` Agent（Cursor / OpenCode 等）**：`npx skills add wjj-cyber/prompt-architect`
- **手动**：克隆或下载本仓库，将整个目录放到 `skills/prompt-architect/`，保持 `SKILL.md` 在根部

`plugin.json` 与 `.claude-plugin/` 提供可移植清单；版本在 `plugin.json`、`.claude-plugin/plugin.json`、`CITATION.cff` 中保持一致（`validate_skill.py --strict` 会校验）。

## 目录结构

```text
.
├── SKILL.md                      # 主技能：十层架构、五步工作流、渐进式导航
├── AGENTS.md                     # Agent 中立精简入口
├── plugin.json / .claude-plugin/ # 可移植插件与 marketplace 清单
├── references/                   # 14 份按需加载的方法论模块（含框架与经验手册）
├── assets/lexicon/               # 11 份词库（审美/设计套路/构图/色板/字体/画风/视觉/声音/叙事/场景/替换表）
├── assets/workflows/             # AIGC 工作流手册（编辑四段式 + 22 条任务链）
├── assets/patterns/              # 30 张模式卡片（分析/写作/创作/工程）
├── assets/prompt-library/        # 144 条成品提示词（含 12 套审美预设 + 12 条设计审美）
├── assets/templates/             # 五类提示词骨架 + 生成运行记录模板
├── examples/                     # 端到端案例（需求 → 成品提示词 → 门禁核对）
├── scripts/                      # 零依赖 Python 3 工具（含质量断言执行器）
├── evals/                        # 触发词测试集 + 质量断言集
├── index.json                    # 机器可读目录（由 scripts/build_index.py 生成）
├── LEARNING-PATH.md              # 7 天学习路径
├── tests/test_scripts.py         # 脚本单元测试
├── REFERENCES.md                 # 开源项目参考与致谢
├── SECURITY.md / CODE_OF_CONDUCT.md / CITATION.cff / .editorconfig
├── .pre-commit-config.yaml
├── CHANGELOG.md / CONTRIBUTING.md / LICENSE / README.md
```

## 快速开始

```bash
# 1. 提示词机械质量门禁（A3 时长冲突 / B2 数值玄学 / D2 接缝缺失 / E1 泛用负面词…）
python scripts/check_prompt.py my_prompt.md

# 2. 结构 / 链接 / 评测集 / 隐私扫描；--strict 额外校验清单版本与正文 Agent 中立性
python scripts/validate_skill.py --strict

# 3. 离线回归 description 触发表现（无需 API/CLI），可与历史报告对比
python scripts/eval_trigger.py --json > baseline.json
python scripts/eval_trigger.py --baseline baseline.json

# 4. 可选：用真实模型 CLI 复测触发率（读取 stdin，输出 YES/NO）
python scripts/eval_trigger.py --model-cmd "your-cli -p"

# 5. 运行质量断言集（含反例检出测试）
python scripts/eval_quality.py

# 6. 检索词库、模式卡片与成品提示词库
python scripts/prompt_library.py --list
python scripts/prompt_library.py --tag 雨夜
python scripts/prompt_library.py --show P-V05
python scripts/prompt_library.py --patterns
python scripts/prompt_library.py --pattern PAT-A01
python scripts/prompt_library.py --lexicon visual --keyword 逆光

# 7. 重建 / 校验机器可读目录 index.json
python scripts/build_index.py
python scripts/build_index.py --check

# 8. 运行单元测试
python -m unittest discover -s tests -v
```

注意：脚本只捕捉可机械判定的问题，不能替代 `references/selfcheck.md` 的语义自检与导演级判断。

## 版本

- **v1.9.0**（2026-12-29）：对齐官方 Agent Skills 规范（frontmatter 字段、规范一致性校验），新增机器可读目录 `index.json` 与 `LEARNING-PATH.md`。
- **v1.8.0**（2026-12-29）：新增设计品味手册、陈词滥调对照表、`DESIGN.md` 模板与 12 条设计审美成品，成品库扩至 144 条。
- **v1.7.0**（2026-12-29）：新增审美体系（原则/构图/色板/字体排版/艺术指导/10 维评分卡）、12 套审美风格预设与审美案例，成品库扩至 132 条。
- **v1.6.0**（2026-12-29）：新增画风库（100+ 风格）、AIGC 场景库（10 类交付）、工作流手册（22 条任务链），成品提示词扩至 120 条。
- **v1.5.0**（2026-12-29）：扩容至 30 张模式卡片、72 条成品提示词与 16 种质量断言（12 条评测用例）。
- **v1.4.0**（2026-12-29）：补齐中英对照词库、24 条可直接复制的成品提示词、框架谱系与实战经验手册，新增 `prompt_library.py` 检索命令行。
- **v1.3.0**（2026-12-29）：补全模型适配、一致性锁定、参数复现、失败与停止条件、安全合规、上下文与输出契约、编排评估 7 大模块，新增质量断言集与运行记录模板。
- **v1.2.0**（2026-12-29）：补齐多 Agent 清单与安装方式、`AGENTS.md`、端到端案例库、社区治理文件、`--strict` 校验与 `--baseline` 评测回归对比。
- **v1.1.0**（2026-12-29）：可执行工具链（质量门禁、技能包校验、离线触发词评测）、5 类填空模板与测试。
- **v1.0.0**（2026-12-29）：首个开源版本，含主技能、5 份参考文档与 22 条触发词测试集。

## 许可

[MIT](LICENSE) — 自由使用、修改、分发，保留版权与许可声明即可。

---

<sub>致谢：若干社区开源实践启发了本项目的结构与工具设计，清单见 [REFERENCES.md](REFERENCES.md)。</sub>
