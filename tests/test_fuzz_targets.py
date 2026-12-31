"""The fuzz targets, without the fuzzer: their seeds, the faults they catch, and how they start."""

import subprocess
import sys
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "fuzz")]
import fuzz_theme  # noqa: E402

TARGETS = (fuzz_theme,)
# Starts a target as a program, on a computer that has no fuzzer.
ALONE = """
import runpy, sys
sys.modules["atheris"] = None
runpy.run_path(sys.argv[1], run_name="__main__")
"""


class TestFuzzTargets(unittest.TestCase):
    """The target, with the seeds in Git."""

    def test_no_seed_breaks_a_target(self) -> None:
        """No seed breaks a target."""
        for target in TARGETS:
            folder = ROOT / "fuzz/corpus" / target.__name__.removeprefix("fuzz_")
            seeds = sorted(folder.iterdir())
            self.assertGreaterEqual(len(seeds), 2)
            for seed in seeds:
                with self.subTest(seed.name):
                    self.assertIsNone(target.check(seed.read_bytes()))

    def test_faults_are_caught(self) -> None:
        """A check that lets a bad script or picture through is reported."""
        for name, seed in (("check_script", b"Plymouth.SetNothing(1);"), ("png_size", b"no picture")):
            with mock.patch.object(fuzz_theme.plymouth, name, return_value=(1, 1)):
                with self.assertRaises(AssertionError):
                    fuzz_theme.check(seed)

    def test_a_target_starts_with_and_without_the_fuzzer(self) -> None:
        """With the fuzzer, a target hands over its check and starts; without it, it ends well."""
        for target in TARGETS:
            fuzzer = types.SimpleNamespace(Setup=mock.Mock(), Fuzz=mock.Mock())
            with mock.patch.object(target, "atheris", fuzzer):
                target.main()
            fuzzer.Setup.assert_called_once_with(sys.argv, target.check)
            fuzzer.Fuzz.assert_called_once_with()
            done = subprocess.run([sys.executable, "-c", ALONE, target.__file__], capture_output=True, text=True)
            self.assertEqual((done.returncode, done.stdout, done.stderr), (0, "", ""))


if __name__ == "__main__":
    unittest.main()
