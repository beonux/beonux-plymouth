"""The list of files in a release."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import sbom  # noqa: E402


class TestFileList(unittest.TestCase):
    """scripts/sbom.py names each file with its SHA-256."""

    def setUp(self) -> None:
        """A folder with one file, outside of Git."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        (self.folder / "a.txt").write_text("a", encoding="utf-8")

    def say(self, *words: str) -> tuple[int, str]:
        """The status and the words of the program."""
        with contextlib.redirect_stdout(io.StringIO()) as said, contextlib.redirect_stderr(said):
            return sbom.main(list(words)), said.getvalue()

    def test_a_folder_without_git_is_listed_too(self) -> None:
        """The file is there with its checksum, with and without the program git."""
        for found in (sbom.shutil.which("git"), None):
            with mock.patch.object(sbom.shutil, "which", return_value=found):
                (entry,) = sbom.build_spdx_document(self.folder)["files"]
            self.assertEqual(entry["fileName"], "a.txt")
            self.assertTrue(entry["checksums"][0]["checksumValue"].startswith("ca978112ca1bbdca"))

    def test_the_list_is_printed_or_written(self) -> None:
        """Both ways give the same list, and it holds the themes."""
        status, said = self.say()
        target = self.folder / "new/list.json"
        self.assertEqual((status, self.say("--output", str(target))[0]), (0, 0))
        self.assertEqual(said, target.read_text(encoding="utf-8"))
        self.assertIn("themes/beonux/beonux.script", [entry["fileName"] for entry in json.loads(said)["files"]])

    def test_two_lists_that_differ_are_a_fault(self) -> None:
        """--verify compares two runs, and says when they differ."""
        self.assertEqual(self.say("--verify")[0], 0)
        with mock.patch.object(sbom, "compared_builds", return_value=(False, 1, "x")):
            self.assertEqual(self.say("--verify")[0], 1)


if __name__ == "__main__":
    unittest.main()
