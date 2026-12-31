"""A release holds what it should."""

from __future__ import annotations

import re
import shutil
import subprocess
import tarfile
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestThemes(unittest.TestCase):
    """What a person sees is the same in the dark and in the light."""

    def test_both_themes_say_the_same_words(self) -> None:
        """Every sentence on the screen is in both scripts, in the same order."""
        dark, light = (
            re.findall(r'"([A-Z][^"]{6,})"', (ROOT / f"themes/{name}/{name}.script").read_text(encoding="utf-8"))
            for name in ("beonux", "beonux-porcelain")
        )
        self.assertIn("Caps Lock is on.", dark)
        self.assertEqual(dark, light)


class TestRelease(unittest.TestCase):
    """scripts/release.sh, in a copy of the repository with one commit."""

    def setUp(self) -> None:
        """Copy the files that Git knows, and commit them."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.copy = Path(folder.name) / "copy"
        listed = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT, text=True)
        for name in filter(None, listed.split("\0")):
            (self.copy / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, self.copy / name)
        self.run_in_copy("git", "init", "-q")
        self.run_in_copy("git", "add", "-A")
        self.run_in_copy("git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                         "-c", "commit.gpgsign=false", "commit", "-q", "-m", "test")

    def run_in_copy(self, *words: str) -> str:
        """Run a program in the copy, and return what it prints."""
        done = subprocess.run(words, cwd=self.copy, capture_output=True, text=True, check=False)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout

    def test_a_release_is_the_source_with_its_checksums(self) -> None:
        """The same commit gives the same archive, and the recipe names its checksum."""
        self.assertIn("gives the same files", self.run_in_copy("scripts/release.sh", "twice"))
        sums = self.run_in_copy("scripts/release.sh", "sums")
        archive = next((self.copy / "dist").glob("*.tar.gz"))
        recipe = (self.copy / "dist/PKGBUILD").read_text(encoding="utf-8")
        checksum = re.search(rf"([0-9a-f]{{64}})  {archive.name}", sums)[1]
        self.assertIn(f"sha256sums=('{checksum}')", recipe)
        self.assertEqual(len(sums.splitlines()), 3)
        with tarfile.open(archive) as held:
            names = held.getnames()
        self.assertTrue(any(name.endswith("/Makefile") for name in names))

    def test_the_notes_are_those_of_the_version(self) -> None:
        """What the changelog says about this version, without its heading."""
        notes = self.run_in_copy("scripts/release.sh", "notes")
        self.assertTrue(notes.strip().startswith("- "))
        self.assertNotIn("## [", notes)

    def test_an_unknown_part_is_refused(self) -> None:
        """A word that release.sh does not know ends with 2."""
        done = subprocess.run(["scripts/release.sh", "publish"], cwd=self.copy, capture_output=True, check=False)
        self.assertEqual(done.returncode, 2)


if __name__ == "__main__":
    unittest.main()
