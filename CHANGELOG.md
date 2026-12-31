# 更新日志

## v1.12.0 — 2026-12-31

**库存扩容：成品库 200 条、模式卡 40 张、词库 14 份**

- 新增 `assets/lexicon/negative-prompts.md`：负面词库（画质 / 人物 / 物体 / 视频专属 / 音频五类，中英对照，按失败模式分组），含「不支持负面字段的模型怎么办」正向改写对照表。
- 新增 `assets/lexicon/characters.md`：角色词库（脸型五官 / 发型 / 肤色年龄 / 表情 / 姿态 / 服装 / 配饰 / 身份气质锚），附防漂移设定卡写法。
- 新增 `assets/lexicon/environments.md`：场景环境词库（自然 / 城市 / 室内 / 幻想 / 时间天气 / 环境细节元素），附场景组合公式。
- 成品提示词扩至 **200 条**：新增图像 20 条（电商白底、美食、建筑、工笔仕女、二次元、宠物、悬浮产品、写实老人、概念艺术、赛博夜市、复古餐厅、微距、包装、儿童插画、城市夜景、服装平铺、汽车、婚纱、森林晨雾、深色 UI）、视频 10 条（产品环绕、咖啡拉花、舞者剪影、雨夜驾车 POV、鲸鱼纪录片、动画奔跑、生日蜡烛、运动鞋广告、四季变换、城市苏醒）、文本 10 条（用户画像、会议纪要、命名 slogan、SEO 大纲、代码注释、单元测试、竞品分析、翻译审校、直播话术、可视化建议）。
- 新增 10 张模式卡（音频 4 / 商业 4 / 视频 2），总 40 张。
- 模型适配样例（P-M01–P-M16）与电商五段式结构纳入词库与模式卡；清单版本同步 1.12.0。

## v1.11.0 — 2026-12-29

**模型适配全面补齐（2026-12 版）**

- 重写 `references/model-playbooks.md`：新增图片 10 类模型矩阵（Midjourney V8.2/V7、FLUX.2/Kontext/FLUX.3、GPT-image、Nano Banana Pro、Seedream/即梦 5.x、Ideogram v3/v4、Recraft v4、SDXL、Firefly、Wan 文生图）与视频 12 类模型矩阵（Veo 3.1、Kling 2.5–V4、Seedance 2.x、Hailuo 02、Runway Gen-4/4.5、Wan 2.5/2.6、Vidu Q2–Q4、PixVerse V6/V7、Luma Ray3、Pika 2.5、Sora 2 已停服说明）；补充参数语法速查、负面词真相、能力横向对比（音频 / 首尾帧 / 多镜头 / 多模态参考）、跨模型迁移四步与更新后的重试诊断表。
- 新增 `assets/prompt-library/model-adapted.md`：16 条「同题多模型」样例（图片题 8 条：MJ / FLUX.2 / GPT-image / Nano Banana Pro / Seedream / SDXL / Ideogram / Recraft；视频题 8 条：Veo 3.1 / Kling 3.0 / Seedance 2.0 / Runway / Wan 2.6 / Vidu / Hailuo 02 / Luma），每条带「适配要点」。
- `scripts/prompt_library.py`：新增 `--model <名称>` 按目标模型过滤（支持别名，如 mj→Midjourney、可灵→Kling、即梦→Seedream）、`--models` 覆盖统计，并解析显示「适配要点」。
- `SKILL.md` 描述与实际能力同步：补充 Kling / Seedance / Wan / Hailuo / Vidu / PixVerse / GPT-image / Nano Banana / Seedream / Ideogram / Recraft 等模型名，导航增加模型适配与同题样例入口。
- 成品提示词扩至 **160 条**；清单版本同步 1.11.0。

## v1.10.0 — 2026-12-29

**项目主页与可发现性改造：一句话说清、更吸引人、更易被关注**

- 重写 `README.md`：顶部 SVG 横幅与徽章、一句话定位、三个痛点对照、Before/After 示例、亮点总表、30 秒上手、按问法找入口、适合/不适合谁、质量基线。
- 新增 `README.en.md` 英文首页、`FAQ.md`（11 问）、`ROADMAP.md`（路线图与已发布版本）。
- 新增 `.github/ISSUE_TEMPLATE/`（bug / feature / prompt submission / config）与 `PULL_REQUEST_TEMPLATE.md`。
- 澄清项目边界：不生成图片/视频、不调用 API，只负责把提示词写对、写全、写好看。
- 清单与元数据版本同步 1.10.0；`index.json` 重新生成。

## v1.9.0 — 2026-12-29

**对齐官方 Agent Skills 规范，补齐机器可读目录与学习路径**

- `SKILL.md` frontmatter 补齐官方字段：`license`、`compatibility`、`metadata`（author / version / spec），继续保留 WorkBuddy 所需的 `agent_created`。
- 新增 `scripts/build_index.py` 与根目录 `index.json`：由脚本生成的机器可读目录（144 条成品提示词、30 张模式卡、11 份词库、工作流、模板、案例、脚本），支持 `--check` 校验是否过期。
- `scripts/validate_skill.py` 新增官方规范一致性检查（name 规则、description ≤1024、compatibility ≤500、metadata 映射、正文 ≤500 行、引用层级提示），`--strict` 额外校验 `index.json` 与当前内容同步。
- 新增 `LEARNING-PATH.md`：7 天学习路径（每天配对应文档与练习）。
- `REFERENCES.md` 角落增补官方仓库（Anthropic/OpenAI/Google/Meta/Microsoft/xAI）。
- 清单版本同步 1.9.0。

## v1.8.0 — 2026-12-29

**设计审美加强：设计品味手册、去套路清单、DESIGN.md 模板与 12 条设计审美成品**

- 新增 `references/design-taste.md`：三秒开场法则、先找参照只借关系、10 条设计品味原则、字体版面速配、图形图标与图像联动、交付前 10 项设计评审。
- 新增 `assets/lexicon/design-cliches.md`：界面/平面/图像/文案四类陈词滥调与替代方案（默认紫蓝渐变、卡片三连、01/02 编号、发光描边、假 Logo、emoji 图标等）及 30 秒去套路检查。
- 新增 `assets/templates/design-md.md`：品牌/系列 `DESIGN.md` 设计系统 DNA 模板（色彩角色与占比、字体层级、间距栅格、圆角光影、组件图标、动效、禁区）。
- 新增 `assets/prompt-library/design-taste.md` 12 条设计审美成品：极简 SaaS、暗黑看板、编辑风专题、静奢官网、新粗野海报、便当盒作品集、陶土色品牌页、终端技术风、纸感 Zine、克制玻璃拟态、移动端商品页、发布会幻灯片。
- 新增 `examples/05-design-taste.md` 端到端设计品味案例；`SKILL.md` 导航补充设计品味与 DESIGN.md；成品库扩至 **144 条**；清单版本同步 1.8.0。

## v1.7.0 — 2026-12-29

**审美体系加强：原则库、构图库、色板库、字体排版、艺术指导方法、12 套审美预设**

- 新增 `assets/lexicon/aesthetics.md`：10 条底层审美原则、色彩/光影/质感审美规则、**10 维审美评分卡（≥16 分交付）**、去廉价感/去 AI 味对照表。
- 新增 `assets/lexicon/compositions.md`（24 种构图写法与常见错误）、`palettes.md`（30 套命名色板含色值与气质）、`typography.md`（字体气质对照 + 排版七原则 + 稳妥写法）。
- 新增 `references/art-direction.md`：审美简报、从参考图提取 12 维审美 DNA、三版审美提案、A/B 对照、迭代循环与训练法。
- 新增 `assets/templates/moodboard.md` 审美简报模板；新增 `examples/04-art-direction.md` 端到端审美案例（20/20 评分）。
- 新增 `assets/prompt-library/aesthetic-presets.md` 12 套审美风格预设：静奢老钱、侘寂、北欧极简、日式无印、法式慵懒、美式复古、奶油风、东方禅意、暗黑高级、青橙电影、复古胶片、高级黑白。
- `SKILL.md` 的「先查再写」升级为四坐标（审美方向 / 交付场景 / 画风 / 任务类型）；成品库扩至 **132 条**；清单版本同步 1.7.0。

## v1.6.0 — 2026-12-29

**覆盖面大幅扩宽：画风库 + AIGC 场景库 + 工作流手册 + 成品库扩至 120 条**

- 新增 `assets/lexicon/styles.md`：6 大维度 100+ 画风词条（艺术流派 / 插画动漫 / 3D 渲染 / 设计风格 / 材质工艺 / 年代与摄影），中英对照 + 风格混搭避坑。
- 新增 `assets/lexicon/scenes.md`：10 类交付场景（商业电商 / 社媒内容 / 品牌平面 / 空间建筑 / 影视出版 / 游戏互动 / 个人生活 / 办公知识 / 音频数字人）的规格与提示词要素。
- 新增 `assets/workflows/aigc-playbook.md`：编辑类四段式与 22 条 AIGC 工作流（局部重绘 / 扩图 / 换背景 / 去杂物 / 换色 / 换装 / 线稿上色 / 老照片修复 / 多图一致 / 表情包 / 海报 / Logo / UI / 包装 / 分镜 / 音乐 / 数字人 / 图生视频 / 首尾帧等）及重绘幅度等要点。
- 成品提示词库从 72 条扩至 **120 条**：新增画风 16 条（敦煌、水墨、工笔、浮世绘、美漫、厚涂、赛博国风、蒸汽波、Y2K、孟菲斯、包豪斯、暗黑哥特、低多边形、体素、盲盒潮玩、治愈动画）、AIGC 工作流 16 条、音频音乐 8 条、视频工作流 8 条。
- `SKILL.md` 更新「先查再写」三坐标（场景 / 画风 / 任务类型）与导航；清单版本同步 1.6.0。

## v1.5.0 — 2026-12-29

**资产库扩容：30 张模式卡片 + 72 条成品提示词 + 16 种断言**

- 新增 `assets/patterns/` 30 张模块化模式卡片（分析 8 / 写作 8 / 创作 8 / 工程 6），每张含用途、触发、步骤、输出格式、约束与可复制模板。
- 成品提示词库从 24 条扩至 **72 条**：新增视频 16、图像 16、文本 16 条高频场景（美食/旅行/宠物/时尚/运动/访谈/科普/修复/周报/邮件/PPT/简历/面试/社媒/SQL/教学等）。
- `scripts/eval_quality.py` 断言类型从 6 种扩至 **16 种**（新增 min_chars、regex_match、regex_forbid、section_order、no_pii、tag_balance、no_fence、max_lines），评测用例扩至 12 条并支持直接引用成品库 ID。
- `scripts/prompt_library.py` 支持模式卡片检索（`--patterns` / `--pattern PAT-A01`）。
- 清单版本同步 1.5.0。

## v1.4.0 — 2026-12-29

**创作硬货补齐：词库 + 框架 + 实战经验 + 24 条成品提示词**

- 新增 `assets/lexicon/` 四份词库：视觉（风格/画种/光影/镜头构图/色彩/材质/氛围物理现象/质量词）、声音（环境声/音效/台词/配器/静默）、叙事（情绪/发散方法/节拍装置/3+1 提案）、空泛词→可执行指令替换表，均为中英对照。
- 新增 `assets/prompt-library/` 24 条可直接复制的成品提示词：视频 8 条、图像 8 条、文本/系统提示词 8 条，覆盖人像、广告、黑色电影、POV 循环、产品棚拍、摘要抽取、代码审查等场景。
- 新增 `references/frameworks.md`（RTF / CO-STAR / CRISPE / 五要素 / 时间轴公式 → 十层映射）与 `references/experience-playbook.md`（A/B 级经验共识 + 症状修法速查）。
- 新增 `scripts/prompt_library.py`：按 ID / 标签 / 关键词 / 分类 / 随机检索提示词，并可按关键词查词库。
- `SKILL.md` 加入「先查再写」原则与对应导航；清单版本同步 1.4.0。

## v1.3.0 — 2026-12-29

**功能模块补全：从「十层架构方法论」扩展到「上下文工程 + 一致性 + 安全合规 + 评测闭环」**

- 新增 7 份方法论模块：`model-playbooks.md`（各模型格式/长度/音频/负面词与重试诊断）、`consistency.md`（设定库/编号引用/素材一对一职责/声音身份卡）、`parameter-log.md`（参数与复现记录）、`failure-recovery.md`（信息不足策略/停止条件/失败归因）、`safety-compliance.md`（授权/提示注入隔离/PII 与供应链）、`context-and-contracts.md`（上下文排序/缓存/输出契约/自由度校准）、`orchestration.md`（编排/评估闭环/何时不用）。
- 新增 `assets/templates/run-log.md` 生成运行记录模板。
- 新增 `evals/evals.json` 质量断言集与 `scripts/eval_quality.py` 断言执行器（含反例检出测试）。
- `scripts/check_prompt.py` 扩展 A5 素材职责、E2 正负对应、G1 停止条件、G2 不可信数据隔离四条规则。
- `SKILL.md` 更新渐进式导航表、反馈回路与适用边界；清单版本号同步至 1.3.0。

## v1.2.0 — 2026-12-29

**补齐跨 Agent 分发、案例库与治理能力**

- 新增可移植清单 `plugin.json`、`.claude-plugin/plugin.json`、`.claude-plugin/marketplace.json` 与 `AGENTS.md`，README 补齐 Claude Code / Codex / 通用 `npx skills add` 安装命令及「按问法找入口」映射表。
- 新增 `examples/` 三个端到端案例（视频 POV 骑行 / 电影海报 / 电商客服系统提示词），呈现「需求 → 成品提示词 → 门禁核对」。
- 新增 `SECURITY.md`、`CODE_OF_CONDUCT.md`、`CITATION.cff`、`.editorconfig`、`.pre-commit-config.yaml`、`REFERENCES.md`。
- `validate_skill.py` 新增 `--strict`：校验多处清单版本号一致性与方法论正文的 Agent 中立性。
- `eval_trigger.py` 新增 `--baseline`：与历史 `--json` 报告对比准确率/精确率/召回率/F1 变化。

## v1.1.0 — 2026-12-29

**功能性升级：从纯文档技能包升级为「方法论 + 可执行工具链」**

- 新增 `scripts/check_prompt.py`：将 `selfcheck.md` 中可机械判定的规则做成零依赖命令行门禁（A3 时长冲突、B1 空泛形容词、B2 数值玄学、B3 亮色许可区、D2 尾帧/衔接、D7 机位四要素、D9 静默设计、E1 泛用负面词、F2 篇幅超载）。
- 新增 `scripts/validate_skill.py`：校验 frontmatter、Markdown 链接、评测集结构与内容文件隐私安全。
- 新增 `scripts/eval_trigger.py`：22 条触发词测试集的离线词面基线评测与阈值扫描，支持 `--model-cmd` 接外部模型 CLI 复测，替代原先只能手工推演的 note。
- 新增 `assets/templates/` 五类可填空成品模板：video / image / longform / report / system-prompt。
- 新增 `tests/test_scripts.py`、`CONTRIBUTING.md`、`.gitignore`。
- `SKILL.md` 按技能规范完善 frontmatter（第三人称 description、`agent_created: true`）并新增「渐进式资源导航」表。

## v1.0.0 — 2026-12-29

- 首个开源版本：`SKILL.md`、5 份参考文档、22 条触发词测试集、MIT 许可证。
