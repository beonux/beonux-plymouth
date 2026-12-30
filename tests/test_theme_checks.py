"""The theme check accepts a copy of the themes, and names each fault made in it."""

import contextlib
import importlib.util
import io
import re
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("check_plymouth", ROOT / "scripts/check-plymouth.py")
check_plymouth = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_plymouth)


def picture(width: int, height: int) -> bytes:
    """The first bytes of a PNG, which hold its size."""
    size = width.to_bytes(4, "big") + height.to_bytes(4, "big")
    return check_plymouth.PNG_SIG + b"\0\0\0\rIHDR" + size


class TestThemeChecks(unittest.TestCase):
    """Each test changes a copy, never the pictures of this repository."""

    def setUp(self) -> None:
        """Copy the themes, and point the check at the copy."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.copy = Path(folder.name)
        self.theme = self.copy / "themes/beonux"
        shutil.copytree(ROOT / "themes", self.copy / "themes")
        moved = mock.patch.object(check_plymouth, "ROOT", self.copy)
        moved.start()
        self.addCleanup(moved.stop)

    def complaint(self) -> str:
        """Check the copy, which must fail, and return the message."""
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as stop:
            check_plymouth.main()
        self.assertEqual(stop.exception.code, 1)
        return err.getvalue()

    def test_both_themes_pass_and_every_picture_is_counted(self) -> None:
        """Both themes pass, and each of their 24 pictures is counted."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(check_plymouth.main(), 0)
        self.assertIn("verified 2 themes (beonux, beonux-porcelain), 24 PNG assets", out.getvalue())

    def test_a_missing_file_is_named(self) -> None:
        """A file that is not there is named."""
        for name, words in (
            ("beonux.plymouth", "Missing theme descriptor: themes/beonux/beonux.plymouth"),
            ("beonux.script", "Missing script file: themes/beonux/beonux.script"),
            ("lock.png", "Missing referenced image lock.png in themes/beonux"),
        ):
            with self.subTest(name):
                path = self.theme / name
                before = path.read_bytes()
                path.unlink()
                self.assertIn(words, self.complaint())
                path.write_bytes(before)

    def test_a_fault_in_a_theme_file_is_named(self) -> None:
        """A fault in the descriptor or the script is named."""
        for name, old, new, words in (
            ("beonux.plymouth", r"\[script\]", "[other]", "Missing required sections"),
            ("beonux.plymouth", "ModuleName=script", "ModuleName=text", "Expected ModuleName=script"),
            ("beonux.script", r"\Z", "{", "Unbalanced braces"),
            ("beonux.script", r"\Z", "(", "Unbalanced parentheses"),
            ("beonux.script", r"Plymouth\.SetQuitFunction", "Other", "Missing callback Plymouth.SetQuitFunction"),
            ("beonux.script", r"\Z", "Plymouth.SetMessageFunction(message_cb);\n", "Plymouth has no SetMessageFunction"),
            ("beonux.script", r'Image\("', 'Picture("', "No Image() references"),
        ):
            with self.subTest(words):
                path = self.theme / name
                before = path.read_text(encoding="utf-8")
                text, count = re.subn(old, new, before)
                self.assertGreater(count, 0, old)
                path.write_text(text, encoding="utf-8")
                self.assertIn(words, self.complaint())
                path.write_text(before, encoding="utf-8")

    def test_a_fault_in_a_picture_is_named(self) -> None:
        """A picture that is not a PNG, has no size or is too small is named."""
        for name, content, words in (
            ("lock.png", b"", "Not a valid PNG: themes/beonux/lock.png"),
            ("lock.png", check_plymouth.PNG_SIG, "Not a valid PNG: themes/beonux/lock.png"),
            ("lock.png", b"GIF89a" + bytes(30), "Not a valid PNG: themes/beonux/lock.png"),
            ("lock.png", picture(20, 0), "Zero-sized PNG: themes/beonux/lock.png"),
            ("logo@2x.png", picture(65, 89), "logo@2x.png (65x89) must be 2x logo.png (65x89) in beonux"),
        ):
            with self.subTest(words, content=content):
                path = self.theme / name
                before = path.read_bytes()
                path.write_bytes(content)
                self.assertIn(words, self.complaint())
                path.write_bytes(before)


if __name__ == "__main__":
    unittest.main()
