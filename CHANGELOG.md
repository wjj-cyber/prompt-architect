# 更新日志

## v1.2.0 — 2026-12-29

**参考 GitHub 高星开源项目，补齐跨 Agent 分发、案例库与治理能力**（参考清单见 `REFERENCES.md`）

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
