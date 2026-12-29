# 提示词架构师 · Prompt Architect

> 先立宪，再演戏。

把创作需求写成**导演级、制作级**的提示词，并陪用户把灵感聊出来。这是一份可直接放进 Agent / 大模型工作流的 Skill 包，核心是「十层架构」与「先锁不变量、再写变化」的方法论，并附带可复用的填空模板与确定性自检脚本。

## 适用媒介

- **视频 / 动画**：可灵、即梦、Veo、Sora、Runway
- **图像 / 海报**：Midjourney、Flux、Stable Diffusion
- **LLM 系统提示词与人设**：GLM、GPT、Claude 等
- **长文 / 小说 / 报告 / 文案**

三类入口，一条主干：

| 入口 | 用户状态 | 动作 |
|---|---|---|
| A 灵感模式 | 不知道做什么 | 内部发散 15–20 个候选，给 3+1 个方向 |
| B 意图模式 | 只有文字想法 | 最多 3–5 问，每问带默认值，边问边给草稿 |
| C 升级模式 | 有图/首帧/视频/音频 | 提取视觉/运动/声音 DNA，升级锚点层 |

最终统一汇入：**立宪（不变量）→ 节拍（生成单元）→ 护航（负面词）→ 自检**。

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

## 目录结构

```text
.
├── SKILL.md                      # 主技能：十层架构、五步工作流、导航表
├── references/
│   ├── creative-partner.md       # 三种场景接法、发散方法库、3+1 提案格式
│   ├── precision.md              # 严谨度标尺：每句话写到什么颗粒度
│   ├── video-anatomy.md          # 视频提示词逐层拆解、案例复盘与模板
│   ├── cross-media.md            # 图像/长文/报告/系统提示词的层名映射
│   └── selfcheck.md              # 交付前自检清单
├── assets/templates/             # 五类可直接填空的成品骨架
│   ├── video.md
│   ├── image.md
│   ├── longform.md
│   ├── report.md
│   └── system-prompt.md
├── scripts/                      # 零依赖 Python 3 工具
│   ├── check_prompt.py           # 提示词机械质量门禁（映射 selfcheck 规则）
│   ├── validate_skill.py         # 结构/链接/评测集/隐私扫描
│   └── eval_trigger.py           # 22 条触发词离线基线评测
├── evals/
│   └── trigger-eval.json         # 触发词测试集（12 正例 + 10 干扰项）
├── tests/
│   └── test_scripts.py           # 脚本单元测试（unittest）
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE                       # MIT
└── README.md
```

## 快速开始

将整个 `prompt-architect/` 目录放入 Agent 技能目录（例如 `skills/prompt-architect/`），确保 `SKILL.md` 位于目录根部；`references/`、`assets/`、`scripts/` 与其保持相对路径即可。也可以直接阅读 `SKILL.md` 作为提示词写作规范。

确定性工具均只用 Python 3 标准库：

```bash
# 1. 交付前对提示词做机械质量门禁（A3 时长冲突 / B2 数值玄学 / D2 接缝缺失 / E1 泛用负面词…）
python scripts/check_prompt.py my_prompt.md

# 2. 校验技能包结构、文件链接、评测集与隐私安全
python scripts/validate_skill.py

# 3. 离线回归 description 触发表现（无需 API/CLI）
python scripts/eval_trigger.py

# 4. 可选：用真实模型 CLI 复测触发率（读取 stdin，输出 YES/NO）
python scripts/eval_trigger.py --model-cmd "your-cli -p"

# 5. 运行脚本测试
python -m unittest discover -s tests -v
```

注意：脚本只捕捉可机械判定的问题，不能替代 `references/selfcheck.md` 的语义自检与导演级判断。

## 版本

- **v1.1.0**（2026-12-29）：补齐可执行工具链（提示词质量门禁、技能包校验、离线触发词评测）、5 类填空模板、CI 与测试；按 WorkBuddy 技能规范完善 frontmatter 与渐进式导航。
- **v1.0.0**（2026-12-29）：首个开源版本，包含主技能、5 份参考文档与 22 条触发词测试集。

## 许可

[MIT](LICENSE) — 自由使用、修改、分发，保留版权与许可声明即可。
