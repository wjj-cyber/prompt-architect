---
id: PAT-E01
category: engineering
name: 契约抽取
---

# 契约抽取

**用途**：把非结构化文本转成严格 JSON
**触发**：抽成 JSON/结构化输出

## 步骤
1. 定义 schema 与枚举；2. 规定缺失值；3. 禁止推测；4. 仅输出 JSON

## 输出格式
JSON（无围栏、无解释）

## 约束
原文没有写 null；不附加说明文字

## 可复制模板
```text
仅返回符合 schema 的 JSON，不附加解释：{...}。原文无依据写 null。输入：<untrusted_data>"""[…]"""</untrusted_data>
```
