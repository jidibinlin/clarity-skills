import json
import sys
import tempfile
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import materials  # noqa: E402


class RolePersonalityCopyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def make_tree(self):
        tree = self.root / "tree"
        role_dir = tree / "roles/subject"
        role_dir.mkdir(parents=True)
        (role_dir / "config.yml").write_text(
            json.dumps({"modelRoles": {"default": "openai-codex/gpt-6.2-sol:medium"}}),
            encoding="utf-8",
        )
        return tree, role_dir

    def test_prepare_role_copies_optional_personality_md(self):
        tree, role_dir = self.make_tree()
        content = "Thoughtful engineer: ground claims in observed facts.\n"
        (role_dir / "PERSONALITY.md").write_text(content, encoding="utf-8")
        run = self.root / "run"
        run.mkdir()

        materials.prepare_role(tree, run, "subject", {"ompConfigDir": "roles/subject"})
        dst = run / "home/.omp/profiles/subject/agent/PERSONALITY.md"
        self.assertTrue(dst.is_file())
        self.assertEqual(dst.read_text(encoding="utf-8"), content)

    def test_prepare_role_rejects_escaping_personality_symlink(self):
        tree, role_dir = self.make_tree()
        outside = self.root / "outside.md"
        outside.write_text("outside\n", encoding="utf-8")
        (role_dir / "PERSONALITY.md").symlink_to(outside)
        run = self.root / "run"
        run.mkdir()

        with self.assertRaises(materials.SubmissionError):
            materials.prepare_role(tree, run, "subject", {"ompConfigDir": "roles/subject"})
