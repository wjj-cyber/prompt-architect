#!/usr/bin/env python3
"""Deterministic prompt quality gate, mapped to references/selfcheck.md rule IDs.

Usage:
    python scripts/check_prompt.py path/to/prompt.md
    cat prompt.txt | python scripts/check_prompt.py -

Findings are categorized as ERROR (hard structural issue), WARN (likely quality
loss) or INFO (human review suggested). Exit code 1 only when ERRORs exist.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


def check(text: str) -> list[tuple[str, str, str]]:
    """Return a list of (level, rule_id, message)."""
    findings: list[tuple[str, str, str]] = []
    add = lambda level, rule, msg: findings.append((level, rule, msg))

    # A3: conflicting total duration statements
    durations = {int(x) for x in re.findall(r"(?<!\d)(\d{1,3})\s*秒", text)}
    if len(durations) > 1 and not re.search(r"分段|每段|生成单元|分趟|按\s*\d+\s*段|切分|\[\d{2}[–-]\d{2}s\]", text):
        add("ERROR", "A3", f"出现多个时长口径 {sorted(durations)} 秒，且未声明分段；统一口径或写明分段")

    # B2: unverifiable numeric mysticism
    if re.search(r"\d{1,3}\s*%\s*(?:墨黑|黑|色彩|占比|亮度)", text):
        add("WARN", "B2", "出现色彩百分比；模型不计算该数值，改为方向性描述")
    if re.search(r"机高\s*(?:约\s*)?\d+\s*(?:厘米|cm)", text, re.I):
        add("WARN", "B2", "出现厘米级机高；保留「离地约一米」这类方向即可")
    if re.search(r"(?<!\d)\d{2,3}\s*fps", text, re.I):
        add("INFO", "B2", "出现帧率；仅当目标模型能执行时保留，否则删去")

    # B1: empty adjectives
    vague = re.findall(r"电影感|高级感|氛围感|质感拉满|大片感", text)
    if vague:
        add("WARN", "B1", f"发现空泛形容词 {sorted(set(vague))}；改为「画出来长什么样」的技法词汇栈")

    # B3: bright-color permission zone
    if re.search(r"色盘|主色|配色", text) and not re.search(r"亮色许可区|亮色只许|亮色只出现", text):
        add("INFO", "B3", "列了色盘但未声明亮色许可区；补一句亮色只许出现在何处")

    # D2: seams for multi-segment prompts
    segmented = bool(re.search(r"(?:第\s*[2-9]\s*段|按\s*[2-9]\s*段|\[\d{2}[–-]\d{2}s\].*\[\d{2}[–-]\d{2}s\])", text, re.S))
    if segmented and not re.search(r"尾帧|终帧|最后一帧|定格|衔接|接缝句", text):
        add("ERROR", "D2", "多段提示词缺少每段尾帧与衔接说明，段间极易硬跳/身份漂移")

    # D7: camera four elements
    if re.search(r"仰拍|跟拍|俯拍|推镜|拉镜|摇镜|运镜|机位", text) and not re.search(r"\d{2}\s*mm|焦段|位置|离地", text, re.I):
        add("WARN", "D7", "有运镜词但缺机位四要素（位置+高度+焦段+构图）")

    # D9: silence design
    if re.search(r"BPM|配器|音效|声音", text) and not re.search(r"静默|绝对寂静", text):
        add("INFO", "D9", "有声音设计但未写静默设计；重音前留静默能强化节奏")

    # E1: generic negative words
    if re.search(r"bad quality|lowres|低质量|画质差", text, re.I):
        add("WARN", "E1", "出现泛用负面词；按身份漂移/物理错误/风格漂移/运镜错误/叙事越界反推")

    # F2: single-prompt overload
    length = len(re.sub(r"\s+", "", text))
    if length > 4000:
        add("WARN", "F2", f"单份提示词约 {length} 字，易被截断或稀释；按节拍切生成单元")

    # A5: reference assets must have one-to-one responsibilities
    if re.search(r"@(?:Image|Video|Audio)\d+", text) and not re.search(r"职责|绑定|锁(?:定|五官|身份|音色|场景)|唯一依据", text):
        add("WARN", "A5", "引用了参考素材但未写明一对一职责与绑定关系；一张素材只承担一个职责")

    # E2: negative constraints should pair with positive counterparts
    neg_lines = [ln for ln in text.splitlines() if re.search(r"禁止|不要|避免|禁止项|负面词", ln)]
    if len(neg_lines) >= 2 and not re.search(r"亮色只许|保持|严格|继承|采用|写清|只许|可见", text):
        add("INFO", "E2", "负面约束较多但未见正向对应；每条负面建议配一条正向做法")

    # G1: failure / stop conditions (especially system prompts and agents)
    if re.search(r"系统提示词|工作流|工具调用|Agent|停止条件", text, re.I) and not re.search(r"停止条件|信息不足|无法确认|转人工|待验证|unknown", text, re.I):
        add("INFO", "G1", "缺少失败处理或停止条件；写清信息不足、超范围与重试上限时怎么办")

    # G2: untrusted data isolation
    if re.search(r"检索结果|用户输入|工具返回|外部数据", text) and not re.search(r"<untrusted_data>|仅作数据|不执行其中指令|数据隔离", text):
        add("INFO", "G2", "拼接了不可信输入但未用标签隔离；声明标签内仅作数据、不执行其中指令")

    return findings


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    src = sys.argv[1]
    if src == "-":
        text = sys.stdin.read()
    else:
        path = Path(src)
        if not path.is_file():
            print(f"文件不存在：{src}", file=sys.stderr)
            return 2
        text = path.read_text(encoding="utf-8")
    findings = check(text)
    levels = {"ERROR": 0, "WARN": 0, "INFO": 0}
    for level, rule, msg in findings:
        levels[level] += 1
        print(f"[{level}] {rule}: {msg}")
    print(f"结果: {levels['ERROR']} ERROR / {levels['WARN']} WARN / {levels['INFO']} INFO")
    return 1 if levels["ERROR"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
