"""Unit tests for the deterministic skill scripts."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_prompt  # noqa: E402
import eval_trigger  # noqa: E402
import validate_skill  # noqa: E402


class CheckPromptTests(unittest.TestCase):
    def test_detects_duration_conflict(self):
        findings = check_prompt.check("45 秒原创动画，中段有 15 秒连续剧情。")
        self.assertIn(("ERROR", "A3", findings[0][2]), findings)

    def test_detects_missing_seams(self):
        findings = check_prompt.check("按 3 段切分：\n第 1 段：车把正后方 24mm 跟拍。\n第 2 段：跳下台阶。")
        self.assertTrue(any(rule == "D2" and level == "ERROR" for level, rule, _ in findings))

    def test_detects_numeric_mysticism(self):
        findings = check_prompt.check("35% 墨黑，机高 10 厘米，电影感拉满，bad quality。")
        rules = {rule for _, rule, _ in findings}
        self.assertTrue({"B1", "B2", "E1"}.issubset(rules))

    def test_clean_prompt_has_no_errors(self):
        text = (
            "【定义】15 秒原创黑色犯罪讽刺动画，同一座城市同一个夜晚。\n"
            "【语言】纯二维手绘平面动画，丝网印刷与干笔飞白。\n"
            "【感官】色盘：午夜蓝与酸性黄；亮色只许出现在功能性光源。静止元素保持清晰。\n"
            "【节拍】按 1 段生成。严格衔接上一段尾帧，继承同一主体与道具；尾帧停在空碗与伸出的手。\n"
            "【护航】禁止换脸与道具复制。"
        )
        self.assertFalse(any(level == "ERROR" for level, _, _ in check_prompt.check(text)))


class EvalTriggerTests(unittest.TestCase):
    def test_eval_set_and_offline_run(self):
        cases = json.loads((ROOT / "evals" / "trigger-eval.json").read_text(encoding="utf-8"))["evals"]
        self.assertEqual(len(cases), 22)
        self.assertEqual(sum(c["should_trigger"] for c in cases), 12)
        desc = eval_trigger.load_description(ROOT)
        report = eval_trigger.evaluate_lexical(cases, desc)
        self.assertGreater(report["metrics"]["accuracy"], 0.6)
        self.assertGreater(report["metrics"]["recall"], 0.7)


class ValidateSkillTests(unittest.TestCase):
    def test_package_validation_passes(self):
        errors: list[str] = []
        warnings: list[str] = []
        validate_skill.check_frontmatter(ROOT, errors, warnings, expect_name="prompt-architect")
        links = validate_skill.check_links(ROOT, errors)
        cases = validate_skill.check_evals(ROOT, errors)
        hits = validate_skill.check_privacy(ROOT, errors, warnings)
        validate_skill.check_strict(ROOT, errors, warnings)
        validate_skill.check_spec_conformance(ROOT, errors, warnings)
        validate_skill.check_index_sync(ROOT, errors)
        self.assertEqual(errors, [])
        self.assertGreater(links, 10)
        self.assertEqual(cases, 22)
        self.assertEqual(hits, 0)

    def test_strict_detects_version_mismatch(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "plugin.json").write_text('{"version": "1.0.0"}', encoding="utf-8")
            (root / ".claude-plugin").mkdir()
            (root / ".claude-plugin" / "plugin.json").write_text('{"version": "2.0.0"}', encoding="utf-8")
            errors: list[str] = []
            warnings: list[str] = []
            validate_skill.check_strict(root, errors, warnings)
            self.assertTrue(any("版本不一致" in e for e in errors))


class EvalQualityTests(unittest.TestCase):
    def test_all_assertions_pass(self):
        import subprocess
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "eval_quality.py"), "--json"],
            capture_output=True, text=True, check=True,
        )
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["summary"]["pass_rate"], 1.0)
        self.assertEqual(payload["summary"]["total"], 17)


class ExtendedRuleTests(unittest.TestCase):
    def test_reference_asset_responsibility(self):
        findings = check_prompt.check("严格参考 @Image1 和 @Image2，重绘整段镜头。")
        self.assertTrue(any(rule == "A5" for _, rule, _ in findings))

    def test_stop_condition_and_data_isolation(self):
        text = "你是工单 Agent，工作流：读取检索结果与工具返回后答复。"
        rules = {rule for _, rule, _ in check_prompt.check(text)}
        self.assertTrue({"G1", "G2"}.issubset(rules))


class PromptLibraryTests(unittest.TestCase):
    def test_library_entries_complete(self):
        import prompt_library
        entries = prompt_library.load_entries()
        self.assertEqual(len(entries), 200)
        self.assertTrue(all(e["prompt"] and e["title"] for e in entries))
        self.assertEqual(len({e["id"] for e in entries}), 200)
        patterns = prompt_library.load_patterns()
        self.assertEqual(len(patterns), 40)
        self.assertTrue(all(p["template"] and p["title"] for p in patterns))
        for rel in ("assets/lexicon/styles.md", "assets/lexicon/scenes.md", "assets/workflows/aigc-playbook.md",
                    "assets/lexicon/aesthetics.md", "assets/lexicon/palettes.md", "assets/lexicon/compositions.md",
                    "assets/lexicon/typography.md", "references/art-direction.md",
                    "assets/templates/moodboard.md", "examples/04-art-direction.md",
                    "references/design-taste.md", "assets/lexicon/design-cliches.md",
                    "assets/templates/design-md.md", "examples/05-design-taste.md",
                    "assets/prompt-library/model-adapted.md",
                    "assets/lexicon/negative-prompts.md", "assets/lexicon/characters.md",
                    "assets/lexicon/environments.md"):
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_show_and_lexicon_query(self):
        import subprocess
        show = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "prompt_library.py"), "--show", "P-V05"],
            capture_output=True, text=True, check=True,
        )
        self.assertIn("循环终帧", show.stdout)
        lex = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "prompt_library.py"), "--lexicon", "visual", "--keyword", "逆光"],
            capture_output=True, text=True, check=True,
        )
        self.assertIn("backlighting", lex.stdout)

    def test_model_filter_and_adaptation(self):
        import subprocess
        import prompt_library
        alias_hits = prompt_library.model_matches("Midjourney V8.2 / V7", "mj")
        self.assertTrue(alias_hits)
        entry = prompt_library.load_by_id("P-M11")
        self.assertIn("@图片1", entry["prompt"])
        self.assertIn("导演式", entry["适配要点"])
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "prompt_library.py"), "--model", "kling", "--json"],
            capture_output=True, text=True, check=True,
        )
        ids = [e["id"] for e in json.loads(res.stdout)]
        self.assertIn("P-M10", ids)
        self.assertTrue(all(i.startswith("P-") for i in ids))


class BaselineDeltaTests(unittest.TestCase):
    def test_baseline_delta_cli(self):
        import subprocess
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "baseline.json"
            first = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "eval_trigger.py"), "--json"],
                capture_output=True, text=True, check=True,
            )
            base.write_text(first.stdout, encoding="utf-8")
            second = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "eval_trigger.py"), "--json", "--baseline", str(base)],
                capture_output=True, text=True, check=True,
            )
            payload = json.loads(second.stdout)
            self.assertEqual(payload["delta"]["f1"], 0.0)


if __name__ == "__main__":
    unittest.main()
