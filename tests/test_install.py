"""Exercise the README installer against disposable client directories."""

from pathlib import Path
import os
import re
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
INSTALLER = re.search(
    r"python3 - <<'PY'\n(.*?)\nPY", (ROOT / "README.md").read_text(), re.DOTALL
).group(1)


class InstallTest(unittest.TestCase):
    def run_installer(self, home, codex_home=None):
        environment = {} if codex_home is None else {"CODEX_HOME": str(codex_home)}
        with patch.object(Path, "home", return_value=home), patch.object(
            Path, "cwd", return_value=ROOT
        ), patch.dict(os.environ, environment, clear=True):
            exec(compile(INSTALLER, "README installer", "exec"), {})

    def test_install_and_repeat(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            self.run_installer(home)
            self.run_installer(home)
            for client in (".codex", ".claude", ".grok"):
                link = home / client / "skills" / "pop-quiz"
                self.assertTrue(link.is_symlink())
                self.assertEqual(link.resolve(), ROOT)

    def test_custom_codex_home(self):
        with tempfile.TemporaryDirectory() as directory:
            home = Path(directory)
            codex_home = home / "custom-codex"
            self.run_installer(home, codex_home)
            self.assertEqual((codex_home / "skills" / "pop-quiz").resolve(), ROOT)
            self.assertFalse((home / ".codex").exists())
            (codex_home / "skills" / "pop-quiz").unlink()
            (codex_home / "skills" / "pop-quiz").write_text("preserve")
            with self.assertRaises(SystemExit):
                self.run_installer(home, codex_home)
            self.assertEqual((codex_home / "skills" / "pop-quiz").read_text(), "preserve")

    def test_parent_conflict_prevents_partial_install(self):
        for relative in (".claude", ".claude/skills"):
            with self.subTest(parent=relative), tempfile.TemporaryDirectory() as directory:
                home = Path(directory)
                conflict = home / relative
                conflict.parent.mkdir(parents=True, exist_ok=True)
                conflict.write_text("preserve")
                with self.assertRaises(SystemExit):
                    self.run_installer(home)
                self.assertFalse((home / ".codex").exists())
                self.assertEqual(conflict.read_text(), "preserve")

    def test_conflict_prevents_partial_install(self):
        for kind in ("directory", "file", "dangling-link", "other-checkout"):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as directory:
                home = Path(directory)
                conflict = home / ".claude" / "skills" / "pop-quiz"
                conflict.parent.mkdir(parents=True)
                if kind == "directory":
                    conflict.mkdir()
                elif kind == "file":
                    conflict.write_text("keep this installation")
                elif kind == "dangling-link":
                    conflict.symlink_to(home / "missing")
                else:
                    other = home / "other-checkout"
                    other.mkdir()
                    conflict.symlink_to(other, target_is_directory=True)

                with self.assertRaises(SystemExit):
                    self.run_installer(home)

                self.assertFalse((home / ".codex").exists())
                self.assertFalse((home / ".grok").exists())
                self.assertTrue(conflict.exists() or conflict.is_symlink())
                if kind == "file":
                    self.assertEqual(conflict.read_text(), "keep this installation")


if __name__ == "__main__":
    unittest.main()
