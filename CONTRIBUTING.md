# 贡献指南

欢迎改进提示词方法论、补充媒介适配、完善模板与脚本。

## 提交前检查

```bash
python scripts/validate_skill.py --strict
python scripts/eval_trigger.py --baseline baseline.json   # 可选：与上个版本的 --json 报告对比
python -m unittest discover -s tests -v
```

若改动了 `SKILL.md` 的 `description`，务必对比 `eval_trigger.py` 的召回率/精确率，避免为了覆盖新词而误伤干扰项（22 条评测集）。

## 约定

- 方法论与原则写在 `SKILL.md`，详细案例与清单放 `references/`，可填空骨架放 `assets/templates/`，确定性逻辑放 `scripts/`（仅用 Python 3 标准库）。
- 遵循「先立宪、再演戏」与「渐进式披露」：主文件保持精简，避免与参考文档大段重复。
- 不要在提交中加入个人信息、凭据、内网路径或不可公开的案例素材；`validate_skill.py` 会自动做内容文件隐私扫描。
- 提交信息建议用 `feat:` / `fix:` / `docs:` / `test:` 前缀；版本变更同步更新 `plugin.json`、`.claude-plugin/plugin.json`、`CITATION.cff`、`CHANGELOG.md` 与 `README.md`。

有问题或建议请通过 GitHub Issues 讨论。
