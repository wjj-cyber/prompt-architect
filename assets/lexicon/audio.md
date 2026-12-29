# 声音词库（中英对照 · 视频模型专属）

原生音频能力普及后，声音描述已是**主指令**而非加分项。规则：**台词写原话并点名说话人/语气，环境声与音效分列，音效写进对应时间段**。

## 1. 环境声 Ambient

| 中文 | English |
|---|---|
| 细雨 / 暴雨 | light rain / heavy downpour on pavement |
| 街道车流 | distant traffic hum |
| 咖啡馆背景喧哗 | café murmur and clinking cups |
| 海浪 / 森林风声 | ocean waves / wind through leaves |
| 空调外机嗡鸣 | air conditioner unit hum |
| 风扇转动 | rotating fan blades |
| 老街叫卖与自行车铃 | distant street vendor calls, bicycle bell |
| 深夜电器底噪 | low electrical room tone |

## 2. 音效 Foley（写进时间段）

| 中文 | English |
|---|---|
| 门吱呀 | door creak |
| 水滴 / 雨滴打伞 | water droplet / rain tapping on umbrella |
| 脚步（碎石/木地板/积水） | footsteps on gravel / wooden floor / puddles |
| 瓷器碰撞 / 筷子轻击 | porcelain clink / chopsticks tap |
| 蒸汽声 / 拉环 | espresso steam hiss / can tab pop |
| 纸张翻页 / 笔尖划纸 | page turn / pen scratching |
| 金属碰撞 / 快门 | metallic clank / mechanical shutter click |
| 鼓点起拍 | drum hit marking the downbeat |
| 低频重音 | deep sub-bass impact |

## 3. 台词与口型

- 中文约 **每秒 2.5–3.5 字**，10 秒内最多 25–30 字；英文约每秒 2–3 词。
- 双人对话按时间段切分，写「单人清晰发音、禁止叠声抢词」。
- 写原话 + 说话人 + 语气：`咖啡师抬头，带笑意轻声说："你今天又来早了。"`
- 唇同步：明确要求对白与口型一致；不支持原生音频的模型把台词留后期，只写「无对白/无字幕」。

## 4. 配乐与音色

| 类型 | 关键词 |
|---|---|
| 极简钢琴 / 竖琴 | minimal piano / harp outro |
| 复古犯罪爵士 | vintage crime jazz, big band swing, electro swing |
| 东方器乐 | guzheng / pipa solo, eastern percussion |
| 低频悬疑 | sustained sub-bass drone, heartbeat |
| 质感修饰 | muffled, echoey, lo-fi, whispered, distinct sizzle |

**配器句式**：`[音乐类型]；配器：[乐器清单]；BPM [目标值]；[四音主题旋律在 X 秒后换配器变奏]`。

## 5. 静默设计

静默是最响的重音：重音前写「音乐骤降为持续低频 + 心跳 / 短暂绝对寂静」，下一拍与画面揭示同步引爆。

## 6. 声音绑定与排除

- 音色身份卡：所有镜头复用同一段音色描述，并挂 `@Audio1`。
- 排除项：`不要配乐`、`不要字幕`、`不要 BGM`、`无旁白`。
- 黄金写法：`[10-20s] 镜头柔和环绕……伴随清脆水滴声` —— 声音贴着动作走，不堆在结尾。
