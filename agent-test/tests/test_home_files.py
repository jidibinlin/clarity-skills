import sys
import tempfile
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import materials  # noqa: E402


class HomeFilesCopyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.tree = self.root / "tree"
        self.tree.mkdir()
        self.run = self.root / "run"
        self.run.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_copies_file_and_directory_into_isolated_home(self):
        cfg = self.tree / "home/parallel-design.yml"
        cfg.parent.mkdir(parents=True)
        cfg.write_text("harnesses:\n  omp:\n    proposers: []\n", encoding="utf-8")

        rules_dir = self.tree / "home/rules"
        rules_dir.mkdir(parents=True)
        (rules_dir / "style.md").write_text("---\nalwaysApply: true\n---\nBe clear.\n", encoding="utf-8")

        materials.copy_home_files(
            self.tree,
            self.run,
            {
                ".config/clarity-skills/parallel-design.yml": "home/parallel-design.yml",
                ".agents/rules": "home/rules",
            },
        )

        dst_cfg = self.run / "home/.config/clarity-skills/parallel-design.yml"
        dst_rule = self.run / "home/.agents/rules/style.md"
        self.assertTrue(dst_cfg.is_file())
        self.assertEqual(dst_cfg.read_text(encoding="utf-8"), cfg.read_text(encoding="utf-8"))
        self.assertTrue(dst_rule.is_file())
        self.assertIn("alwaysApply: true", dst_rule.read_text(encoding="utf-8"))

    def test_rejects_disallowed_targets_and_escaping_sources(self):
        src = self.tree / "home/sample.yml"
        src.parent.mkdir(parents=True)
        src.write_text("ok: true\n", encoding="utf-8")

        outside = self.root / "outside.yml"
        outside.write_text("secret: true\n", encoding="utf-8")
        escaped = self.tree / "home/escaped.yml"
        escaped.symlink_to(outside)

        for bad in (
            {".omp/agent/config.yml": "home/sample.yml"},
            {"../escape.yml": "home/sample.yml"},
            {"/abs/path.yml": "home/sample.yml"},
            {".config/escaped.yml": "home/escaped.yml"},
            {".config/missing.yml": "home/does-not-exist.yml"},
        ):
            with self.subTest(bad=bad):
                with self.assertRaises(materials.SubmissionError):
                    materials.copy_home_files(self.tree, self.run, bad)
