# 同题多模型适配样例（16 条）

同一创意分别写给不同模型：看的是**格式、长度、负面词位置、参数与语言**怎么换。模型版本参数以官方当前文档为准。

## P-M01 · 图片题 → Midjourney V8.2 / V7

- 适用：风格化人像、海报情绪图
- 标签：模型适配, Midjourney, 参数, 风格化
- 模型：Midjourney V8.2 / V7
- 适配要点：高信号短语 + `--ar` 等参数置于末尾；`--` 前留空格、参数内无标点；负面只用 `--no`；要 V7 需显式 `--v 7`。

```text
a young woman in a dark trench coat glancing back at camera in a rain-soaked old alley at night, transparent umbrella in right hand, magenta and cyan neon signs reflecting on wet cobblestones, magenta rim light along her hair, soft bounce fill on face, half-body medium shot, 85mm, shallow depth of field, 90s Hong Kong film grain, teal and magenta palette, melancholic quiet mood --ar 3:4 --s 180 --style raw --no text, watermark, plastic skin, extra fingers
```

## P-M02 · 图片题 → FLUX.2

- 适用：写实人像、复杂场景、多参考编辑
- 标签：模型适配, FLUX.2, 自然语言, 主体前置
- 模型：FLUX.2 / FLUX.3
- 适配要点：主体放最前；用真实相机 / 镜头 / 光圈替代「专业摄影」；无负面词全部正向改写；HEX 色值绑定到具体物体；不要写 MJ 参数。

```text
A young woman in a dark trench coat, soaked at the shoulders, glances back at the camera while holding a clear umbrella in her right hand. She stands in a rain-soaked old stone alley at night; wet cobblestones reflect magenta and cyan neon signs. Her coat is a deep charcoal hex #23272B, and the umbrella ribs are brushed steel. Magenta rim light traces her hair from the right, with a soft warm bounce filling her face. Shot on a 35mm cinema lens at f/2, half-body medium shot, shallow depth of field, subtle film grain, quiet and melancholic, no text in the frame.
```

## P-M03 · 图片题 → GPT-image（1.5 / 2）

- 适用：需要精确数量、布局与文字的场景
- 标签：模型适配, GPT-image, 指令式, 版面
- 模型：GPT-image 1.5 / 2
- 适配要点：直接下指令，写清数量、位置、尺寸；负面词不生效，改用「画面中只有…」正向约束；可用引号指定文字；透明底走 API 参数而不写在正文。

```text
生成一张 3:4 竖版插画：雨夜老巷里，一位穿深色风衣的年轻女子站在画面右侧三分之一处，右手撑一把透明雨伞，回头看向镜头。画面中只有这一个人物，不要出现其他人、招牌文字、水印或边框。背景是湿漉漉的石板路与洋红、青蓝色霓虹倒影，85mm 浅景深，电影胶片颗粒，整体清冷而安静。画面内不要渲染任何文字。
```

## P-M04 · 图片题 → Nano Banana Pro（Gemini 3 Pro Image）

- 适用：多轮编辑、参考图一致、中文海报
- 标签：模型适配, Nano Banana Pro, 中文, 多轮编辑
- 模型：Nano Banana Pro
- 适配要点：创意简报式中文自然语言；无独立负面字段，用「保留 / 不要」约束句；支持多轮改图，可在后续轮次只写改动；1K/2K/4K 与比例在界面设置。

```text
创意简报：一张 3:4 竖版写实人像海报。雨夜老巷，湿润石板反射洋红与青蓝霓虹；一位穿炭黑风衣的年轻女子位于画面右侧三分之一，右手撑透明雨伞，侧身回头看向镜头，发丝被右侧霓虹勾出轮廓光，脸部有柔和反光。35mm 镜头、浅景深、轻微胶片颗粒，氛围安静而克制。约束：画面中不要出现任何文字、招牌字样或水印；不要塑料皮肤与多余手指。生成后保留构图，仅将雨势加大一档。
```

## P-M05 · 图片题 → Seedream / 即梦 5.0 / 5.5

- 适用：中文语境、国风、海报排版
- 标签：模型适配, Seedream, 即梦, 中文海报
- 模型：Seedream 5.0 / 5.5 · 即梦
- 适配要点：中文连贯自然句，不堆叠形容词；建议 ≤300 汉字；文字与排版强，但字要少而明确；比例 / 分辨率 / 参考图在接口设置。

```text
雨夜的江南老巷，青石板路泛着水光，两侧是白墙黛瓦与零星的暖黄灯笼。一位穿深青风衣的年轻女子站在巷子右侧，右手撑一把透明伞，侧身回头，安静地看向镜头。画面以青灰、墨蓝为主，只留灯笼的暖橙色作为点缀，光线柔和，背景有细雨与薄雾，35mm 胶片质感，人物清晰、背景微虚。
```

## P-M06 · 图片题 → Stable Diffusion / SDXL

- 适用：本地部署、LoRA / ControlNet、可复现
- 标签：模型适配, SDXL, 标签式, Negative Prompt
- 模型：Stable Diffusion / SDXL
- 适配要点：逗号标签 + 权重 `(word:1.2)`；主体放最前；负向词单独写在 Negative 区；每段 ≤77 token，过长用 `BREAK` 分段。

```text
Positive: (young woman:1.2), dark trench coat, translucent umbrella, glancing back, rain-soaked alley, wet cobblestone, neon reflections, magenta and cyan lighting, rim light, 85mm, shallow depth of field, 90s Hong Kong film, film grain, muted cinematic tones, sharp focus, detailed fabric texture
Negative: text, watermark, logo, plastic skin, blurry, lowres, bad anatomy, extra fingers, deformed hands
```

## P-M07 · 图片题 → Ideogram v3 / v4

- 适用：海报、Logo、带字封面
- 标签：模型适配, Ideogram, 文字渲染, 海报
- 模型：Ideogram v3 / v4
- 适配要点：写句子；要渲染的文字加英文引号且放在最前；文字尽量 ≤4 个词；v3 有负向字段、v4 无，v4 用正向约束。

```text
A moody 3:4 poster with the title "SLOW NIGHT" in thin white serif letters at the top left. Below it, a young woman in a dark trench coat holds a clear umbrella in a rain-soaked alley at night; magenta and cyan neon reflects on wet cobblestones. Right-side rim light on her hair, shallow depth of field, subtle film grain. No additional text, no watermark, clean typography.
```

## P-M08 · 图片题 → Recraft v4 / v4.1

- 适用：品牌图标、Logo、矢量 SVG
- 标签：模型适配, Recraft, 矢量, 品牌设计
- 模型：Recraft v4 / v4.1
- 适配要点：配方式 `[主体] [风格] [构图] [约束]`；v4 无负向字段；颜色可在接口用 `controls.colors` 限定；要可编辑矢量就选 SVG 输出。

```text
[SUBJECT] Minimal line-art emblem of a crescent moon cradling a coffee bean, [STYLE] Swiss International Typographic style, 2px uniform strokes, rounded terminals, [COMPOSITION] centered on a 1:1 square canvas with generous margins, [CONSTRAINTS] single ink color #1F3A5F on transparent background, flat vector, no gradients, no shadows, no lettering
```

## P-M09 · 视频题 → Veo 3.1

- 适用：电影级短片、原生音画、对白
- 标签：模型适配, Veo, 散文, 原生音频
- 模型：Veo 3.1
- 适配要点：100–200 词连贯散文，写清因果；对白加引号与语言语气；环境声与音效单列一句；**必须写 `no subtitles`**；时长 / 比例走 API（单段约 8 秒）。

```text
Early morning in an old stone alley. A man in a grey running jacket jogs into the frame from the left, his breath faintly visible in the cool air, shoes tapping on damp cobblestones. The camera tracks backward ahead of him at chest height, matching his pace; laundry lines and potted plants sway gently as he passes. He slows to a stop at the end of the alley where the river opens up, rests his hands on his knees, and looks up at the sunrise over the water. Warm low sun spills across the wet pavement, mixing with cool morning shade. Handheld documentary feel, 35mm lens, shallow depth of field, natural color grade. Audio: rhythmic footsteps on stone, distant bicycle bell, soft river breeze, quiet ambient music fading in at the end. He says in Mandarin, half out of breath: "赶上了。" No subtitles, no text on screen.
```

## P-M10 · 视频题 → Kling 3.0 / V4

- 适用：中文动作短片、多镜头一条出
- 标签：模型适配, Kling, 中文, 多镜头
- 模型：Kling 3.0 / V4
- 适配要点：中文直白动作描述；多镜头用 `镜头 n, 时长, 描述;` 格式；`negative_prompt` 放独立字段，不写正文；固定机位要明说。

```text
镜头 1, 3, 清晨老城石板巷，一位穿灰色跑步外套的男子从画面左侧慢跑进入，呼吸在冷空气中泛白，摄影机在胸前高度后退跟拍。;
镜头 2, 2, 他跑到巷口河边的栏杆前减速停下，双手扶膝，抬头望向河面上的日出，尾帧停在他抬头的侧脸与晨光。;
整体风格：35mm 手持纪实感，浅景深，暖冷对比的晨光；摄影机保持稳定，不甩镜，不出现画面文字。
```

## P-M11 · 视频题 → Seedance 2.0 / 2.5

- 适用：多模态参考、导演式分镜、音效
- 标签：模型适配, Seedance, 导演式, 多模态参考
- 模型：Seedance 2.0 / 2.5
- 适配要点：导演式写法，用 `@图片1` / `@视频1` / `@音频1` 绑定素材职责并写在开头；中文建议 ≤500 字；多镜头按时间段拆；句末写排除约束。

```text
【参考】@图片1 为唯一人物依据，锁定灰色跑步外套与面部；@图片2 为唯一下一场景依据（老城巷口）；两张素材各只承担一个职责，不混用。

【风格】35mm 手持纪实感，浅景深，清晨冷暖对比光，轻微胶片颗粒。

【时间轴】
镜头1（0–3s）：男子从巷口左侧慢跑进入，摄影机在胸前高度后退跟拍，石板路湿润反光；
镜头2（3–5s）：他跑到河边栏杆前减速停下，双手扶膝抬头望日出，尾帧停在他的侧脸与晨光。

【声音】石板上的脚步声、远处自行车铃、河面风声；结尾轻音乐渐入，无旁白、无字幕。

【约束】不换装、不换脸、不出现画面文字与水印。
```

## P-M12 · 视频题 → Runway Gen-4 / 4.5

- 适用：图生视频、精确运镜、剪辑素材
- 标签：模型适配, Runway, 运动描述, 图生视频
- 模型：Runway Gen-4 / 4.5
- 适配要点：30–60 词运动描述；一条只写一个机位；用 `Use image 1 as the first frame.` 句式；无负向字段，句末写排除句。

```text
Use image 1 as the first frame. A man in a grey running jacket jogs down an early-morning stone alley toward camera, breathing visibly in cool air. Smooth backward tracking shot at chest height, constant speed, damp cobblestones passing beneath. Soft low sunrise light from the right. No text, no logos.
```

## P-M13 · 视频题 → Wan 万相 2.6

- 适用：中文多镜头、原生音频、可控负面词
- 标签：模型适配, Wan, 中文, 多镜头, negative_prompt
- 模型：Wan 2.6
- 适配要点：中文自然语言；多镜头用 `Shot 1 [0-3s]: …` 并设 `shot_type=multi`；`negative_prompt` 放独立字段；比例 / 时长 / 分辨率走 API。

```text
Shot 1 [0-3s]: 清晨老城石板巷，一位穿灰色跑步外套的男子从左侧慢跑进入，摄影机在胸前高度后退跟拍，晨光从右侧低角度照来，石板泛着微湿反光。
Shot 2 [3-5s]: 他跑到巷口河边栏杆前减速停下，双手扶膝，抬头望向河面日出，尾帧衔接这一段并停在他的侧脸与晨光上。
整体风格：35mm 手持纪实感，浅景深，自然胶片颗粒；声音：脚步声、远处自行车铃、河面风声与轻音乐渐入。
```

## P-M14 · 视频题 → Vidu Q2 / Q3 / Q4

- 适用：动漫 / 写实长篇片段、音画直出
- 标签：模型适配, Vidu, 公式法, 首尾帧
- 模型：Vidu Q3 / Q4
- 适配要点：按「主体在场景做什么 + 环境 + 风格；镜头：…；动态：…」公式写；镜头与动态单独成句；首尾帧走 start-end 入口。

```text
清晨的老城石板巷里，一位穿灰色跑步外套的男子慢跑着穿过巷道，最后在河边栏杆前停下抬头看日出；环境是湿润的石板路、晾衣绳和远处薄雾中的河道；35mm 手持纪实风格，晨光冷暖对比。镜头：低机位后退跟拍后缓慢推近至人物侧脸。动态：中等动态，动作连贯自然。
```

## P-M15 · 视频题 → Hailuo 02 / 2.3

- 适用：运镜直控、性价比短片
- 标签：模型适配, Hailuo, 运镜指令, 简短
- 模型：Hailuo 02 / 2.3
- 适配要点：简短英文描述 + 官方 `[命令]` 运镜（组合 ≤3 个）；动作顺序用 `then`；只写一个主动作；没有负向字段与原生音频。

```text
A man in a grey running jacket jogs down a wet old stone alley at sunrise, breath visible in cool air. He slows to a stop by the river railing, puts his hands on his knees, then looks up at the rising sun. [Tracking backward] [Push in] [Static shot] Warm low sunlight, shallow depth of field, handheld documentary feel, no text.
```

## P-M16 · 视频题 → Luma Ray3 / PixVerse V7

- 适用：物理质感、HDR、关键帧；或时间轴多拍
- 标签：模型适配, Luma, PixVerse, 时间轴
- 模型：Luma Ray3 / PixVerse V7
- 适配要点：Luma 用自然语言 + 参考 `image1` / `cref`，写清关键帧与物理细节；PixVerse 用 50–80 词三句（主体+动作+地点 → 运镜 → 时间轴节拍），首帧模式与参考模式不混用。

```text
A man in a grey running jacket jogs into a wet old stone alley at sunrise, breath faintly visible. The camera tracks backward at chest height at a steady pace, water droplets flicking from his shoes. He slows to a stop at the river railing and lifts his head toward the sunrise. Keyframes: start on his back, end on his profile in warm rim light. Natural physics, wet stone reflections, 35mm handheld, subtle film grain, no text.
```
