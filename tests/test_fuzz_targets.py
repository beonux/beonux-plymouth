"""The fuzz targets, without the fuzzer: their seeds, the faults they catch, and how they start."""

import subprocess
import sys
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "fuzz")]
import fuzz_i18n_and_manifest  # noqa: E402
import fuzz_observability_and_config  # noqa: E402

TARGETS = (fuzz_i18n_and_manifest, fuzz_observability_and_config)
# Starts a target as a program, on a computer that has no fuzzer.
ALONE = """
import runpy, sys
sys.modules["atheris"] = None
runpy.run_path(sys.argv[1], run_name="__main__")
"""


class TestFuzzTargets(unittest.TestCase):
    """Both targets, with the seeds in Git."""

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
        """A parser that lets a bad value through is reported."""
        catalog = fuzz_i18n_and_manifest.i18n_catalog
        with mock.patch.object(catalog, "validate_sha256_manifest", return_value=[("a" * 64, "../b")]):
            with self.assertRaises(AssertionError):
                fuzz_i18n_and_manifest.check(b"")
        parser = fuzz_observability_and_config.observability
        with mock.patch.object(parser, "parse_telemetry_json", return_value={"schema": "other"}):
            with self.assertRaisesRegex(ValueError, "invariant violated"):
                fuzz_observability_and_config.check(b"")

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
