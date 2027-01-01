"""A release holds what it should."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import tarfile
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# The tests say themselves whether a tag is there, also when GitHub runs them for one.
BRANCH = {**os.environ, "GITHUB_REF_TYPE": "branch"}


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

    def test_every_sentence_is_there_in_english_and_french(self) -> None:
        """No line takes a sentence without its other language, and the recovery key is named after the first wrong answer."""
        script = (ROOT / "themes/beonux/beonux.script").read_text(encoding="utf-8")
        pairs = re.findall(r'word\("([^"]+)", "([^"]+)"\)', script)
        self.assertEqual(len(pairs), 6)
        self.assertEqual(re.findall(r'say\(\d, "[^"]', script), [])
        self.assertTrue(all(english != french for english, french in pairs))
        self.assertIn('if (state.wrong > 0) say(1, word("You can also type your recovery key."', script)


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
        self.run_in_copy("git", "-c", "user.name=Sebastien Rousseau", "-c", "user.email=t@example.invalid",
                         "-c", "commit.gpgsign=false", "commit", "-q", "-m", "test")

    def run_in_copy(self, *words: str) -> str:
        """Run a program in the copy, and return what it prints."""
        done = subprocess.run(words, cwd=self.copy, env=BRANCH, capture_output=True, text=True, check=False)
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
        self.assertEqual(len(sums.splitlines()), 4)
        with tarfile.open(archive) as held:
            names = held.getnames()
        self.assertTrue(any(name.endswith("/Makefile") for name in names))

    def test_the_title_names_the_band_of_the_series(self) -> None:
        """A new series is refused until it has a band of its own."""
        self.assertEqual(self.run_in_copy("scripts/release.sh", "title"), "beonux-plymouth 0.0.1 (Prodigy)\n")
        script = self.copy / "scripts/release.sh"
        script.write_text(script.read_text().replace("version=$(python3 -I scripts/check_versions.py --print)", "version=0.1.0"))
        done = subprocess.run(["scripts/release.sh", "title"], cwd=self.copy, capture_output=True, text=True, check=False)
        self.assertEqual((done.returncode, done.stdout), (1, ""))
        self.assertIn("0.1.0 has no band yet", done.stderr)

    def test_the_notes_are_those_of_the_version(self) -> None:
        """The four parts of the standard, with the changelog, the commits and the checksums in them."""
        early = subprocess.run(["scripts/release.sh", "notes"], cwd=self.copy, capture_output=True, check=False)
        self.assertEqual(early.returncode, 1, "without checksums there are no notes")
        self.run_in_copy("scripts/release.sh", "source")
        sums = self.run_in_copy("scripts/release.sh", "sums")
        notes = self.run_in_copy("scripts/release.sh", "notes")
        self.assertEqual(re.findall(r"^## .*", notes, re.MULTILINE), ["## Highlights ⭐️", "## What's Changed", "## Checksums"])
        self.assertRegex(notes, r"## What's Changed\n\n\* test by @\S+ in https://\S+/commit/[0-9a-f]{40}\n")
        highlights = notes.split("## What's Changed")[0].split("\n\n")[1].splitlines()
        self.assertIn(len(highlights), range(2, 5))
        for line in highlights:
            self.assertRegex(line, r"^\* \*\*[^*]+\*\*: \S")
        self.assertIn(f"```text\n{sums}```", notes)
        self.assertTrue(notes.rstrip().endswith("/commits/v0.0.1"), notes[-90:])
        self.run_in_copy("git", "-c", "tag.gpgsign=false", "tag", "v0.0.0")
        self.assertIn("/compare/v0.0.0...v0.0.1", self.run_in_copy("scripts/release.sh", "notes"))

    def test_a_tag_needs_its_day(self) -> None:
        """The heading of the version says when it came out. A trial goes without."""
        (self.copy / "dist").mkdir()
        (self.copy / "dist/SHA256SUMS").write_text("0  nothing\n", encoding="utf-8")
        page = self.copy / "CHANGELOG.md"
        text = re.sub(r"(?m)^(## \[[0-9.]+\] - ).*$", r"\1{}", page.read_text(encoding="utf-8"), count=1)
        for day, kind, code in (("Unreleased", "tag", 1), ("Unreleased", "branch", 0), ("2027-01-01", "tag", 0)):
            page.write_text(text.replace("{}", day, 1), encoding="utf-8")
            done = subprocess.run(["scripts/release.sh", "notes"], cwd=self.copy, env={**BRANCH, "GITHUB_REF_TYPE": kind},
                                  capture_output=True, text=True, check=False)
            self.assertEqual(done.returncode, code, (day, kind, done.stderr))
            self.assertEqual("has no day" in done.stderr, code == 1)

    def test_an_unknown_part_is_refused(self) -> None:
        """A word that release.sh does not know ends with 2."""
        done = subprocess.run(["scripts/release.sh", "publish"], cwd=self.copy, capture_output=True, check=False)
        self.assertEqual(done.returncode, 2)


if __name__ == "__main__":
    unittest.main()
