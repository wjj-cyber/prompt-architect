<p align="center">
  <img src="assets/media/banner.svg" alt="Prompt Architect — 提示词架构师" width="100%">
</p>

<h1 align="center">提示词架构师 · Prompt Architect</h1>

<p align="center"><b>把一句模糊的想法，写成导演级、能直接用、还好看的提示词。</b></p>

<p align="center">
  <a href="https://github.com/wjj-cyber/prompt-architect/releases"><img src="https://img.shields.io/badge/version-1.12.0-0B0D10?style=flat-square" alt="version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-B6FF3C?style=flat-square" alt="license"></a>
  <img src="https://img.shields.io/badge/Agent%20Skills-spec%20aligned-0B0D10?style=flat-square" alt="spec">
  <img src="https://img.shields.io/badge/prompts-200-B6FF3C?style=flat-square" alt="prompts">
  <img src="https://img.shields.io/badge/python-stdlib%20only-0B0D10?style=flat-square" alt="python">
</p>

<p align="center"><a href="README.en.md">English</a> | 简体中文</p>

## 这是什么？

**Prompt Architect 是一个开源的 Agent 技能包（Skill）**：它不生成图片、不生成视频，而是负责把「想做的事」翻译成**结构完整、风格清楚、可直接投喂给模型**的提示词，并且把审美、词库、现成范例与自动检查一并打包好。

装进任何会读 `SKILL.md` 的 Agent（Claude Code / Codex / Cursor / WorkBuddy / OpenCode…）后，当你说了下面这些话，它会自动接管：

> 「不知道拍什么」「帮我写个 15 秒视频提示词」「这张图手崩了，帮我改」「这张海报怎么这么土」「帮我 review 一下这段系统提示词」

也可以完全当一本手册用：不装 Agent，直接翻词库、抄成品、跑校验脚本。

## 它解决三个具体问题

| 痛点 | 常见做法 | Prompt Architect 的做法 |
|---|---|---|
| **写得像许愿**：一堆形容词，模型自由发挥 | 堆「电影感、高级感、超多细节」 | **十层架构**：先锁不变量（风格/色彩/角色/空间），再写节拍，最后加护航与自检 |
| **一改就崩**：改了这句话，风格/人物又漂了 | 整篇重写，越改越乱 | **按层归因**：锚点层通过后保持不动，只改对应层；翻车有诊断表 |
| **看不出哪不对 / 审美廉价** | 凭感觉「再加点词」 | **审美体系 + 10 维评分卡**（≥16 分才交付）、去套路清单、12 套审美预设、设计品味评审 |

## 30 秒看差别

**Before**（大部分人写的）：

```text
做一个咖啡海报，高级感，电影感光影，超高清，氛围感拉满
```

**After**（本技能的 `P-S01` 静奢老钱风 + 审美锚，节选）：

```text
一只手工陶杯放在深胡桃木桌面，旁边一枝干枯尤加利，背景为深色书房一角。
色调：暖米 #E8E2D5 为主、烟草棕与墨黑为辅，古铜金只作极小点缀；低饱和、克制，亮色只许出现在杯沿高光。
光线：左侧大窗柔和侧光，暗部保留细节；杯身有一道细而干净的轮廓光。
构图：主体居右三分之一，左侧 40% 为纯色暗部留白（放标题）；85mm 微距，浅景深。
禁止：高饱和促销色、霓虹、塑料高光、居中堆叠、多余文字。
```

更多前后对照见 [examples/](examples/)（POV 骑行、电影海报、客服系统提示词、静奢腕表、设计品味落地页）。

## 亮点一览

| 类别 | 内容 |
|---|---|
| **方法论** | 十层架构、三类入口（灵感 / 意图 / 升级）五步流、框架谱系（RTF / CO-STAR / CRISPE / 五要素 / 时间轴）|
| **审美与设计品味** | 原则库、24 种构图、30 套命名色板、字体排版、10 维评分卡、12 套审美预设、去套路清单、`DESIGN.md` |
| **词库** | 14 份中英对照词库：100+ 画风、10 类 AIGC 交付场景、视觉 / 声音 / 叙事 / 角色 / 场景 / 负面词 / 空泛词替换 |
| **拿来就能用** | **200 条**成品提示词（视频 / 图像 / 文本 / 音频 / 审美预设 / 设计审美 / 同题多模型）、**40 张**模式卡片、8 个填空模板 |
| **模型适配** | 图片 10 类（Midjourney / FLUX.2 / GPT-image / Nano Banana Pro / Seedream / Ideogram / Recraft / SDXL / Firefly / Wan 文生图）+ 视频 12 类（Veo 3.1 / Kling 3.0+ / Seedance 2.x / Wan 2.6 / Hailuo 02 / Runway / Vidu / PixVerse / Luma / Pika / Sora 2 已停服说明），含参数语法、负面词位置、首尾帧与音频对照 |
| **AIGC 工作流** | 编辑类四段式 + 22 条任务链（局部重绘 / 扩图 / 换色 / 换装 / 修复 / 多图一致 / 图生视频…）|
| **确定性工具链** | 提示词质量门禁、技能包校验、触发词评测、质量断言、词库检索、目录生成——全部零依赖 Python 标准库 |
| **工程化** | Agent 中立、对齐官方 Agent Skills 规范、多 Agent 安装、可评测可回归、MIT 许可 |

## 30 秒上手

```bash
# 1) 找一条接近的成品，直接抄
python scripts/prompt_library.py --list
python scripts/prompt_library.py --tag 雨夜
python scripts/prompt_library.py --show P-V05

# 2) 写成自己的文件，过一道质量门禁（A3 时长冲突 / B2 数值玄学 / D2 接缝缺失…）
python scripts/check_prompt.py my_prompt.md

# 3) 按 10 维审美评分卡自检（见 assets/lexicon/aesthetics.md），≥16 分再交付
```

**安装给 Agent 用**（任选其一）：

- **Claude Code**：`/plugin marketplace add wjj-cyber/prompt-architect` → `/plugin install prompt-architect`
- **Codex**：`codex plugin marketplace add wjj-cyber/prompt-architect` → `codex plugin add prompt-architect`
- **通用 `SKILL.md` Agent**：`npx skills add wjj-cyber/prompt-architect`
- **手动**：把本仓库放进 `skills/prompt-architect/`，保持 `SKILL.md` 在根部

## 按问法找入口

| 你会说 | 它做什么 |
|---|---|
| 「不知道拍什么」「帮我出个创意」 | A 灵感模式：内部发散 15–20 个候选，给 3+1 个方向（3 稳妥 + 1 大胆） |
| 「帮我写个 15 秒视频提示词」 | B 意图模式：最多 3–5 问、每问带默认值，边问边给可生成草稿 |
| 「这张图手崩了 / 视频糊 / 风格不对」 | C 升级模式：提取参考 DNA，定位到层，只改对应层 |
| 「这段 prompt 怎么样，帮我看看」 | 跑 `check_prompt.py` + 语义自检清单，给可执行修法 |
| 「要高级、不能土」「换种画风」 | 审美简报 + 色板 / 构图 / 审美预设 / 去套路清单 |
| 「换到 Midjourney / 系统提示词怎么写」 | 媒介层名映射与对应模板 |
| 「帮我做套换装 / 扩图 / 修复 / 图生视频」 | AIGC 工作流四段式（保留 → 改 → 目标 → 不能动） |

## 十层架构

| 层 | 名称 | 管什么 |
|---|---|---|
| L0 | 锚点 Anchor | 参考图 / 首帧 / 范文 / 数据源 |
| L1 | 定义 Definition | 时长、类型、基调、时空统一律 |
| L2 | 语言 Language | 媒介、技法、造型语言、语汇、法则 |
| L3 | 感官 Sensory | 色彩、材质、光线、字体、声音质感 |
| L4 | 主体 Subject | 角色 / 物件的身份、道具、弧线、连续性 |
| L5 | 结构 Structure | 镜头语言 / 叙事结构 |
| L6 | 节拍 Beats | 时间轴 / 场景节拍，每段 = 一个生成单元 |
| L7 | 变化 Change | 唯一允许变化的地方 |
| L8 | 声音 Sound | 音乐、音效、语气、旁白、静默设计 |
| L9 | 护航 Guardrails | 负面词、硬约束、自检、停止条件 |

**三条铁律**：前七层是宪法，先定死再写剧情；L7 是唯一变量；L8–L9 负责护航。顺序不能反。

## 项目里有什么

```text
.
├── SKILL.md                      # 主技能：十层架构、五步工作流、渐进式导航
├── AGENTS.md                     # Agent 中立精简入口
├── plugin.json / .claude-plugin/ # 可移植插件与 marketplace 清单
├── README.en.md / FAQ.md / LEARNING-PATH.md / ROADMAP.md
├── references/                   # 16 份按需加载的方法论（审美/设计品味/框架/模型适配/一致性/合规/评测…）
├── assets/
│   ├── lexicon/                  # 14 份中英词库（审美/构图/色板/字体/画风/视觉/声音/叙事/场景/角色/环境/负面词/替换表）
│   ├── workflows/                # AIGC 工作流手册（编辑四段式 + 22 条任务链）
│   ├── patterns/                 # 40 张模式卡片（分析 / 写作 / 创作 / 工程）
│   ├── prompt-library/           # 200 条成品提示词（视频 / 图像 / 文本 / 音频 / 审美预设 / 设计审美）
│   ├── templates/                # 五类提示词骨架 + 运行记录 + moodboard + DESIGN.md
│   └── media/                    # 横幅与图片资源
├── examples/                     # 5 个端到端案例（需求 → 成品 → 门禁/审美核对）
├── scripts/                      # 零依赖 Python 3 工具（门禁 / 校验 / 评测 / 检索 / 目录）
├── evals/                        # 22 条触发词测试 + 16 条质量断言
├── index.json                    # 机器可读目录（build_index.py 生成）
├── tests/test_scripts.py         # 单元测试
├── CITATION.cff / SECURITY.md / CODE_OF_CONDUCT.md / CONTRIBUTING.md / CHANGELOG.md
└── REFERENCES.md                 # 致谢与灵感来源（角落）
```

## 质量保障（不是嘴上说说）

每次改动都可以本地一键复验：

```bash
python scripts/validate_skill.py --strict   # 结构 / 链接 / 隐私 / 官方规范 / 清单版本 / 中立性
python scripts/eval_trigger.py              # 22 条触发词离线回归，可与 baseline 对比
python scripts/eval_quality.py              # 16 条质量断言（含反例检出）
python scripts/prompt_library.py --list     # 160 条成品检索
python scripts/prompt_library.py --models   # 模型覆盖统计
python scripts/prompt_library.py --model kling   # 按模型过滤（midjourney / veo / 即梦 / flux ...）
python scripts/build_index.py --check       # 目录是否过期
python -m unittest discover -s tests -v     # 单元测试
```

当前基线：**200 条成品 0 ERROR**、**质量断言 17/17**、**单元测试 14/14**、**隐私扫描 0 命中**、**官方校验 PASS**、**63 条链接有效**。

## 适合谁 / 不适合谁

**适合**：用 AI 做视频 / 图像 / 文案 / 产品设计的人；需要批量产出但仍要风格统一的创作者；把提示词当工程产物管理的团队；想系统提升审美的爱好者。

**不适合**：想要「一键出图模型」的人（这里不生成图像）；只想要 100 个猎奇 prompt 的人；不想了解任何方法、只愿复制一句话的人（当然，你也可以只抄 `assets/prompt-library/`）。

## 参与与路线图

- 想一起改：先看 [CONTRIBUTING.md](CONTRIBUTING.md)，从 [ROADMAP.md](ROADMAP.md) 或 issue 里挑一个「good first issue」。
- 新学：按 [LEARNING-PATH.md](LEARNING-PATH.md) 的 7 天路径练一遍。
- 常见疑问：[FAQ.md](FAQ.md)。
- 如果它帮你少改几版提示词，欢迎点个 Star ⭐ 让更多人看到。

## 版本

当前 **v1.11.0**；完整历史见 [CHANGELOG.md](CHANGELOG.md)。

## 许可

[MIT](LICENSE) — 自由使用、修改、分发，保留版权与许可声明即可。

---

<sub>致谢：若干社区开源实践启发了本项目的结构与工具设计，清单见 [REFERENCES.md](REFERENCES.md)。</sub>
