---
name: prompt-architect
description: "提示词架构师：把创作需求写成导演级、制作级的提示词，并陪用户把灵感聊出来。当用户处于三类场景时应使用本技能：①不知道做什么、想找创意（帮定题材/画风/材质，给 3+1 个方向）；②只有文字想法、没有参考图（主动问清关键信息，边问边给草稿）；③给了参考图/首帧/视频/音频（提取视觉/运动/声音 DNA，升级提示词）。凡是在写、改、审 prompt 或提示词时应使用本技能：视频生成（Veo、可灵 Kling、Seedance、即梦、Runway、万相 Wan、Hailuo、Vidu、PixVerse）、图像生成（Midjourney、FLUX、Stable Diffusion、GPT-image、Nano Banana、Seedream、Ideogram、Recraft）、LLM 系统提示词与人设（GLM、GPT、Claude 等）、小说/长文与报告文案提示词。用户不提'提示词'也应触发：说'不知道拍什么''帮我出个创意''该怎么描述''出图手崩/视频糊/风格不对，帮我改'、贴 prompt 求评价。内置十层架构与'先立宪、再演戏'方法论，以及可复用的模板与自检脚本。"
license: MIT
compatibility: Optional Python 3.8+ for bundled scripts; no network or OS-specific access required.
metadata:
  author: wjj-cyber
  version: "1.12.0"
  spec: agentskills.io/specification
agent_created: true
---

# 提示词架构师

一句话方法论：**先立宪，再演戏**。

前 60% 的篇幅锁死所有不变量（风格、色彩、角色、道具、空间、时间、声音），后 40% 才允许剧情发生。多数人写提示词是从"画面"开始、凭感觉带出风格——顺序反了，一致性自然失控。

这份技能教你像导演一样思考：提示词不是"描述场景"，而是**压缩的制作文档**——风格圣经 + 分镜表 + 声音设计 + 护航清单。长度是完整性的副产品，不是目标。

---

## 零、先判断：用户在哪一档

用户带着什么来，决定你怎么接。动笔前先判断档位：

| 档位 | 信号 | 你的动作 |
|---|---|---|
| **A 没想法** | "不知道做什么""帮我出个创意" | 进入灵感模式：内部先发散 15–20 个候选，筛出 3+1 个方向（3 个稳妥 + 1 个大胆），用画面语言聊 |
| **B 只有文字** | 给了题材/故事/主题，无图 | 进入意图模式：主动列"我最想知道的"（模型/用途/情绪/时空/风格/忌讳），最多 3–5 问、每问带默认值，边问边给草稿 |
| **C 有参考** | 上传了图/首帧/视频/音频 | 进入升级模式：提取视觉/运动/声音 DNA，声明参考优先级，列保留/改变清单，升级锚点层 |

三种入口最终汇合到同一条主干：立宪 → 节拍 → 护航 → 自检。**场景只决定入口，不改变主干。**

**对话方式（贯穿三档）**：像一个人在聊灵感，不是客服受理。一次最多 3 个问题、每个带默认值；先给东西再提问；用画面说话不用术语；给推荐不甩选择题。**想象力是硬指标**：给方案前先在内部发散 15–20 个候选再筛选，第一反应几乎总是俗套。详细方法与示例见 `references/creative-partner.md`。

---

## 一、动笔前先侦察：你在为哪个模型写

提示词是写给一个具体模型看的，不是写给读者看的。动笔前确认四件事：

1. **目标媒介**：视频 / 图像 / 长文 / 报告 / 系统提示词？
2. **目标模型与版本**：单次生成多长？支持首帧图吗？支持音频吗？上下文多少 token？支持负面词吗？
3. **生成方式**：单次生成，还是分段多趟拼接？
4. **预算**：token / 字数上限。

模型差异巨大，同一份"神级长文"给错模型等于没写：

| 媒介 | 关键差异 | 对写法的影响 |
|---|---|---|
| 视频（可灵/即梦） | 单次 5–10 秒，长片必须分趟 | 每段自带尾帧与衔接说明 |
| 视频（Veo/Sora） | 部分支持原生音频 | 声音层可内嵌，对白可要求唇同步 |
| 图像（MJ/Flux/SD） | 参数化控制，无时间轴 | 把"层"压成一段密集描述 + 参数 + 负面词 |
| 长文（LLM） | 上下文长，可 few-shot | 用范例锚定风格，比形容词有效十倍 |
| 报告/文案 | 结构即约束 | 先定模板与口径，再填内容 |

---

## 二、十层架构（通用骨架）

写任何提示词，按这个顺序逐层填。前七层是"宪法"，L7 是唯一变量，L8–L9 是护航。

| 层 | 名称 | 管什么 | 写法要点 |
|---|---|---|---|
| **L0 锚点** | Anchor | 参考图/首帧/范文/数据源 | "以 X 为唯一且最高优先级的视觉/事实依据"，逐项复现首帧 |
| **L1 定义** | Definition | 时长/篇幅、类型、基调、时空统一律 | "45 秒原创黑色犯罪讽刺动画，全片同一座城市同一个夜晚" |
| **L2 语言** | Language | 媒介、技法、造型语言、语汇、法则 | 把形容词展开成词汇栈：noir → 丝网印刷+干笔飞白+Art Deco+主观透视 |
| **L3 感官** | Sensory | 色彩、材质、光线、字体、声音质感 | 色盘枚举 + 分布 + **亮色许可区**（亮色只许出现在功能性光源上） |
| **L4 主体** | Subject | 角色/物件/数据实体：身份、比例、道具、弧线、连续性 | 比例、服装细节、**伏笔道具**、行为弧线、变身规则、"唯一道具"锁 |
| **L5 结构** | Structure | 镜头语言 / 叙事结构 | 画幅、镜头群、运镜、视差；幕/场景/节拍表 |
| **L6 节拍** | Beats | 时间轴/场景节拍，**每段 = 一个生成单元** | 每段含：状态、动作节拍、对白、声音、**尾帧 + 衔接说明** |
| **L7 变化** | Change | 唯一允许变化的地方 | 剧情只在这里发生，变化必须由 L4 的伏笔支撑 |
| **L8 声音** | Sound | 音乐/音效/语气/旁白 | 类型、配器、分段 cue 表、**静默设计**（静默是重音） |
| **L9 护航** | Guardrails | 负面词、硬约束、自检 | 按失败模式反推：风格漂移/身份漂移/物理错误/越界 |

**结构关键**：L0–L6 全片不变，L7 是唯一变量，L8–L9 护航。顺序不能反——从 L7 起笔是最常见的失败起点。

---

## 三、五步工作流

### 第一步：侦察
问清媒介、模型、生成方式、预算。没有模型信息时，按"通用长提示词 + 可分段"写，并注明适配建议。

### 第二步：立宪（不变量清单）
问自己：**这部作品里什么永远不变？** 逐项写成宪法：
- 风格与技法（L2）
- 色盘与亮色规则（L3）
- 角色身份与道具连续性（L4）
- 空间与时间统一律（L1）
- 声音风格（L8）

宪法写完再写剧情。一致性不是求出来的，是结构保证的。

### 第三步：讲故事（节拍层）
把 L7 切成节拍段，每段就是一个生成单元。每段必须交代五件事：
1. **起始状态**（承接上一段尾帧）
2. **动作节拍**（动作分解到关键姿态：重心、惯性、预备、缓冲）
3. **对白/文字**（最简：一句台词一个节拍，少对白 = 少翻车点）
4. **声音 cue**
5. **尾帧状态 + 衔接说明**（为多趟生成留接口）

### 第四步：护航（负面词）
不要写"bad quality"。从**本项目的高频翻车点**反推，每条负面词对应一条正向约束（双保险）：
- 身份漂移：换脸、比例变化、服装凭空出现、道具复制、左右手交换
- 物理错误：脚底滑行、原地奔跑、手指数量、穿模、无起跳的飞行
- 风格漂移：写实 3D、二次元、赛博朋克、塑料质感
- 运镜错误：无动机旋转、随机闪白、全画面模糊
- 叙事越界：提前变装、额外字幕、道德说教

### 第五步：自检
用 `references/selfcheck.md` 的清单逐项过，用 `references/precision.md` 的标尺量每一句的颗粒度。重点抓三类病：模板残留、自相矛盾、不可验证的数值玄学。

---

## 四、六条思考原则（可迁移到任何题材）

1. **先锁不变量，再写变化。** 一致性是结构保证的，不是形容词祈求来的。
2. **约束写成"美术指导简报"，不写形容词。** "noir"没用，"丝网印刷+干笔飞白+Art Deco+主观扭曲透视"才有用。每条约束回答"画出来/读起来长什么样"。
3. **故事先于提示词。** 三个细节：伏笔前置（第三幕的道具第一幕就藏好）、同机位对比（用不变的画面证明"变的只有姿态"）、对白经济。提示词的上限是故事的上限。
4. **负面词从失败模式反推。** 每条负面词对应一个正向约束，一正一负双保险。
5. **分段即生成单元。** 每段交代尾帧和衔接，为多趟生成留接口——这是长片的工程思维。
6. **节奏可量化，但只在模型能执行的范围内。** BPM、升格秒数、静止拍数可以给目标；"35% 墨黑""机高 10 厘米"这类模型根本不计算的数字，只是方向不是指令，别当真。

---

## 五、反模式（学它，别学它）

- **模板残留**：写着 45 秒，中段冒出"15 秒连续剧情"——复制粘贴的尸块必须清除。
- **结构复刻 ≠ 严谨**：把范本的段落 1:1 对齐、字数也凑够了，但每层颗粒度没跟上——形式精仿，实质偷懒。学的是因果密度，不是骨架和字数。
- **过度锁死**：每个细节都锁，一处失败全盘崩。锁高风险变量（身份/物理/风格/连续性），放开低风险细节——精度预算见 `references/precision.md`。
- **不可验证的数值玄学**：色彩百分比、机高厘米数、帧率、一拍二。它们消耗注意力却不产生控制力。
- **单 prompt 过长**：近万字会被截断或稀释。实操必须按节拍切生成单元，再给衔接说明。
- **从剧情起笔**：先写画面再补风格，一致性必然失控。
- **强依赖参考图**：图不在场时，角色脸部只剩"橄榄绿、鹰钩鼻"几个字兜底。要么给图，要么把文字锚写足。
- **冗余重复**：风格/色盘/负面反复申明，token 花了增益递减。删掉任何一段应无损，做不到就说明有冗余。

---

## 六、适配目标模型

| 模型 | 适配要点 |
|---|---|
| 可灵 / 即梦 | 单次短，按节拍分趟；首帧图权重最高；负面词支持有限，把关键否定写进正向句 |
| Veo / Sora | 支持原生音频时把 L8 内嵌；对白要求唇同步；镜头语言可更细 |
| Midjourney | 不吃长句：压成密集描述 + `--ar` `--style` `--no` 参数；风格靠 `--sref`/范例图 |
| Flux / SD | 走"标签堆栈 + 权重语法 + 负面词"；概念一致性靠 LoRA/参考图而非文字 |
| LLM 系统提示词 | 结构化：角色→任务→约束→输出格式→few-shot；把"禁止"写成"改做什么" |
| 长文写作 | 人称/时态/语域锁 + 人物声音表 + 节拍表；用范文锚定风格 |

---

## 七、渐进式资源导航

**先查再写**：动笔前先按四件事定坐标——**审美方向**（先写 60 秒美学简报：情绪/参照/禁忌，见 `references/art-direction.md`）、**交付场景**（`assets/lexicon/scenes.md`）、**画风**（`assets/lexicon/styles.md`）、**任务类型**（生成走十层；编辑/换色/扩图/修复等走 `assets/workflows/aigc-playbook.md` 的四段式）。再从 `assets/lexicon/` 词库与 `assets/prompt-library/` 成品提示词里取最接近的一条改写，而不是每次从零起笔。配色从 `palettes.md` 选一套，构图按 `compositions.md` 写死，文字排版看 `typography.md`。词库按类别各取 1–2 个词串成完整句子，不堆 30 个词；一个画面只用一个主风格，混搭要写明主次；抽象氛围词必须翻成可拍摄的光、物、声现象。复制成品后按目标模型删改（见 `references/model-playbooks.md`），并跑 `scripts/check_prompt.py` 过门禁，最后按 `aesthetics.md` 的 10 维评分卡（≥16 分）做审美自检。

按需加载，不必一次读完；遇到具体任务再取对应文件：

| 何时需要 | 加载资源 |
|---|---|
| **审美方向**：定调、审美简报、10 维评分、去廉价感 | [references/art-direction.md](references/art-direction.md) + [assets/templates/moodboard.md](assets/templates/moodboard.md) |
| **设计品味**：海报/页面/UI 的三秒法则、去模板套路、设计评审 | [references/design-taste.md](references/design-taste.md) + [assets/lexicon/design-cliches.md](assets/lexicon/design-cliches.md) |
| **品牌/系列设计系统**：沉淀成可复用的 DESIGN.md | [assets/templates/design-md.md](assets/templates/design-md.md) |
| **设计审美成品**：12 条页面/海报/幻灯片提示词 | [assets/prompt-library/design-taste.md](assets/prompt-library/design-taste.md)（`--tag 设计审美`） |
| **审美词表**：原则/构图/配色/字体排版 | [assets/lexicon/aesthetics.md](assets/lexicon/aesthetics.md)、[compositions.md](assets/lexicon/compositions.md)、[palettes.md](assets/lexicon/palettes.md)、[typography.md](assets/lexicon/typography.md) |
| **审美风格预设**：静奢/侘寂/北欧/无印/法式/美式复古/奶油/禅意/暗黑/青橙/胶片/黑白 | [assets/prompt-library/aesthetic-presets.md](assets/prompt-library/aesthetic-presets.md)（`--tag 审美预设`） |
| **找现成词**：画风/光影/镜头/色彩/材质/声音/叙事/角色/场景/负面词/空泛词替换 | [assets/lexicon/styles.md](assets/lexicon/styles.md)、[visual.md](assets/lexicon/visual.md)、[audio.md](assets/lexicon/audio.md)、[narrative.md](assets/lexicon/narrative.md)、[characters.md](assets/lexicon/characters.md)、[environments.md](assets/lexicon/environments.md)、[negative-prompts.md](assets/lexicon/negative-prompts.md)、[anti-pattern-words.md](assets/lexicon/anti-pattern-words.md) |
| **按交付场景查**：电商/社媒/品牌/空间/影视/游戏/办公/音频 | [assets/lexicon/scenes.md](assets/lexicon/scenes.md) |
| **AIGC 工作流**：局部重绘/扩图/换背景/换色/换装/修复/多图一致/分镜/音乐/数字人/图生视频 | [assets/workflows/aigc-playbook.md](assets/workflows/aigc-playbook.md) |
| **找现成提示词**：160 条可直接复制的成品 | `python scripts/prompt_library.py --list` / `--tag 画风` / `--show P-V05` |
| **找模式卡片**：40 个分析/写作/创作/工程/音频/商业/视频模式 | `python scripts/prompt_library.py --patterns` / `--pattern PAT-A01` |
| **套框架**：RTF / CO-STAR / CRISPE / 五要素 / 时间轴公式 | [references/frameworks.md](references/frameworks.md) |
| **查经验与症状修法**：官方共识、推理模型、翻车速查 | [references/experience-playbook.md](references/experience-playbook.md) |
| 判断用户处于哪档、怎么问、怎么给 3+1 提案 | [references/creative-partner.md](references/creative-partner.md) |
| 逐句核查颗粒度、机位四要素、数字纪律 | [references/precision.md](references/precision.md) |
| 写视频/动画提示词、需要案例复盘与可复用模板 | [references/video-anatomy.md](references/video-anatomy.md) |
| 换媒介（图像/长文/报告/系统提示词） | [references/cross-media.md](references/cross-media.md) |
| 按具体模型调整长度、格式、参数、音频与负面词 | [references/model-playbooks.md](references/model-playbooks.md)（2026-12 版：图片 10 类 / 视频 12 类模型矩阵） |
| 看同一创意怎么写给不同模型 | [assets/prompt-library/model-adapted.md](assets/prompt-library/model-adapted.md)（16 条同题多模型，`--tag 模型适配`） |
| 按模型筛提示词 | `python scripts/prompt_library.py --model kling` / `--models` 看覆盖统计 |
| 锁角色/场景/道具一致性与参考素材职责 | [references/consistency.md](references/consistency.md) |
| 记录参数、单变量 A/B 与复现 | [references/parameter-log.md](references/parameter-log.md) + [assets/templates/run-log.md](assets/templates/run-log.md) |
| 信息不足、翻车归因、停止条件 | [references/failure-recovery.md](references/failure-recovery.md) |
| 授权、提示注入隔离与隐私合规 | [references/safety-compliance.md](references/safety-compliance.md) |
| 上下文排序、缓存、JSON Schema 与自由度校准 | [references/context-and-contracts.md](references/context-and-contracts.md) |
| 任务编排、评估闭环与「何时不用本技能」 | [references/orchestration.md](references/orchestration.md) |
| 交付前逐项过清单 | [references/selfcheck.md](references/selfcheck.md) |
| 需要直接填空的成品骨架 | [assets/templates/video.md](assets/templates/video.md)、[image.md](assets/templates/image.md)、[longform.md](assets/templates/longform.md)、[report.md](assets/templates/report.md)、[system-prompt.md](assets/templates/system-prompt.md) |
| 对成稿做确定性质量门禁 | [scripts/check_prompt.py](scripts/check_prompt.py) |
| 验证技能包结构、链接与隐私安全 | [scripts/validate_skill.py](scripts/validate_skill.py) |
| 回归测试 description 触发表现 | [scripts/eval_trigger.py](scripts/eval_trigger.py) + [evals/trigger-eval.json](evals/trigger-eval.json)（22 条：12 正例 + 10 干扰项） |
| 跑质量断言集（16 种断言） | [scripts/eval_quality.py](scripts/eval_quality.py) + [evals/evals.json](evals/evals.json) |

**何时不用本技能**：用户只问模型价格、订阅对比、安装报错、平台操作，或只要求翻译现成 prompt、写与提示词无关的文章时，不套十层架构（详见 `references/orchestration.md`）。

**反馈回路**：起草 → `python scripts/check_prompt.py <文件>` 抓机械错误 → 按 `references/selfcheck.md` 做语义自检 → 回到对应层修 → 重跑至 0 ERROR 再交付。脚本只捕捉可判定的问题，不能替代导演级判断；自检抓到的每个问题都要回到对应层修，不要打补丁。
