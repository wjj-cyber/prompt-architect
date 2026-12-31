# 负面词库（中英对照 · 按失败模式分类）

用法：负面词**按失败模式反推**，每条负面配一条正向约束（一正一负双保险）。先查目标模型是否支持独立负面字段——SDXL（Negative 框）、Kling（`negative_prompt`）、Wan（`negative_prompt`）、PixVerse（API）、MJ（`--no`，有限）支持；FLUX.2、GPT-image、Nano Banana Pro、Seedream、Ideogram v4、Recraft v4 **没有负面字段**，改用正向描述（见文末）。

## 一、画质通用（图片 / 视频通用）

| 中文 | English |
|---|---|
| 低质量 / 画质差 | low quality, bad quality |
| 模糊 / 失焦 | blurry, out of focus, soft focus |
| 过度锐化 | oversharpened, over-sharpened edges |
| 噪点 / 颗粒过多 | noisy, excessive grain |
| JPEG 压缩痕迹 | jpeg artifacts, compression artifacts |
| 水印 / 文字 / 签名 | watermark, text, logo, signature, subtitle |
| 边缘粗糙 | rough edges, aliased edges |
| 过饱和 / 色偏 | oversaturated, color shift, washed out |

## 二、人物（图片 / 视频通用）

| 失败模式 | 中文 | English |
|---|---|---|
| 手部 | 畸形手、六指、多余手指、断指、手指粘连 | deformed hands, extra fingers, missing fingers, fused fingers, bad anatomy |
| 面部 | 五官扭曲、眼睛不对称、斗鸡眼、面部融化 | distorted face, asymmetric eyes, crossed eyes, melted face |
| 身体 | 多余肢体、断肢、比例失调、脖子过长 | extra limbs, missing limbs, disproportionate body, elongated neck |
| 肤质 | 塑料皮肤、过度磨皮、蜡像感 | plastic skin, over-smoothed skin, waxy texture |
| 一致性 | 换脸、五官变化、年龄跳变 | face swap, facial drift, age jump |

## 三、物体与场景（图片）

| 失败模式 | 中文 | English |
|---|---|---|
| 结构 | 变形、扭曲、结构错误 | deformed, warped, malformed structure |
| 比例 | 比例失调、大小错误 | wrong proportions, scale error |
| 透视 | 透视错误、灭点混乱 | incorrect perspective, broken vanishing point |
| 接触 | 漂浮、悬空、穿模、接触阴影缺失 | floating object, clipping, missing contact shadow |
| 文字 | 乱码、错字、多余文字 | garbled text, gibberish text, wrong characters |
| 重复 | 元素重复、贴图重复 | duplicated elements, tiling artifacts |

## 四、视频专属

| 失败模式 | 中文 | English |
|---|---|---|
| 身份漂移 | 换脸、发型突变、服装变色、道具消失 | identity drift, sudden hairstyle change, clothing color shift, prop vanishing |
| 物理错误 | 滑步、原地漂移、无起跳飞行、穿墙、液体反重力 | foot sliding, moonwalking, flying without takeoff, clipping through walls, reverse gravity liquid |
| 风格漂移 | 画风突变、写实变卡通、色调跳变 | style drift, sudden style change, color grade jump |
| 运镜错误 | 无动机旋转、随机变焦、镜头跳动、闪白 | unmotivated rotation, random zoom, camera jump cut, flash frame |
| 时间轴 | 帧率不稳、动作抽帧、鬼影 | frame stutter, ghosting, temporal flicker |
| 叙事越界 | 字幕、旁白、片头 logo、说教、额外元素 | subtitles, narration, intro logo, moralizing, extra elements |

## 五、音频

| 失败模式 | 中文 | English |
|---|---|---|
| 录音质量 | 爆音、削波、电流声、口水音 | clipping, popping, crackle, mouth clicks |
| 环境 | 背景噪声、混响过重、机械嗡鸣 | background noise, excessive reverb, mechanical hum |
| 节奏 | 节拍不稳、抢拍、拖拍 | tempo drift, rushed phrasing, dragging tempo |

## 六、不支持负面字段的模型怎么办

把「不要 X」改写为「是什么」（正向描述失败状态的反面）：

| 负面写法（无效） | 正向写法（有效） |
|---|---|
| 不要塑料皮肤 | 可见毛孔、绒毛、次表面散射、真实肤色 |
| 不要模糊 | 锐利对焦、细节清晰、边缘干净 |
| 不要多余手指 | 五指自然分开、手部结构准确 |
| 不要水印文字 | 画面无文字区域、纯色背景 |
| 不要变形 | 比例准确、透视一致、结构完整 |

## 七、负面词长度纪律

- 独立字段：5–15 个短语即可，逗号分隔；过长会稀释权重。
- `--no`（MJ）：只放最关键的 3–5 项；`--no` 权重有限，别当垃圾桶。
- 正文排除句：一句话收尾「画面中不出现文字、水印与多余人物」，不要写成段落。
