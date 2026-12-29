# 更新日志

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
