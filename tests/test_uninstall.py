# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""`make uninstall` takes away what `make install` brought, and nothing else."""

import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestUninstall(unittest.TestCase):
    """Both targets, in a folder of their own."""

    def setUp(self) -> None:
        """Install into an empty folder."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.stage = Path(folder.name)
        self.make("install")

    def make(self, target: str) -> None:
        """Run a target of the Makefile there."""
        subprocess.run(["make", "-C", ROOT, target, f"DESTDIR={self.stage}"], check=True, capture_output=True)

    def files(self) -> list[str]:
        """Every file that is there."""
        return sorted(str(path.relative_to(self.stage)) for path in self.stage.rglob("*") if path.is_file())

    def test_every_file_goes(self) -> None:
        """Nothing of ours is left, nor an empty folder of ours, and a second time changes nothing."""
        self.assertGreater(len(self.files()), 20)
        for _ in range(2):
            self.make("uninstall")
            self.assertEqual(self.files(), [])
            left = {str(path.relative_to(self.stage)) for path in self.stage.rglob("*")}
            self.assertEqual(left, {"usr", "usr/share", "usr/share/licenses", "usr/share/plymouth", "usr/share/plymouth/themes"})

    def test_the_files_of_others_stay(self) -> None:
        """Another theme stays, and so does a file that somebody put into ours."""
        others = ["usr/share/plymouth/themes/beonux/own.png", "usr/share/plymouth/themes/spinner/spinner.script"]
        for name in others:
            path = self.stage / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("not ours", encoding="utf-8")
        self.make("uninstall")
        self.assertEqual(self.files(), others)


if __name__ == "__main__":
    unittest.main()
