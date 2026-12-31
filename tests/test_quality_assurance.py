#!/usr/bin/env python3
"""Actions are pinned, and every function says what it is for."""

from __future__ import annotations

import ast
import glob
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def without_docstring(path: Path) -> list[str]:
    """The names in this file that nothing explains."""
    rel = path.relative_to(ROOT).as_posix()
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=rel)
    kinds = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
    named = [node for node in ast.walk(tree) if isinstance(node, kinds) and not node.name.startswith("_")]
    missing = [f"{rel}:{node.name}" for node in named if not ast.get_docstring(node)]
    return missing if ast.get_docstring(tree) else [f"{rel}:<module>", *missing]


class TestQualityAssurance(unittest.TestCase):
    """The workflows and the Python files of this repository."""

    def test_every_workflow_is_pinned_and_codeql_runs(self):
        """Verify every GitHub Action in .github/workflows uses a 40-char commit SHA."""
        self.assertTrue((ROOT / ".github/workflows/codeql.yml").is_file())
        uses_re = re.compile(r"uses:\s+([^\s#]+)")
        sha_re = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_./-]+)?@[0-9a-f]{40}$")
        for wf in sorted(glob.glob(str(ROOT / ".github/workflows/*.yml"))):
            body = Path(wf).read_text(encoding="utf-8")
            self.assertIn("permissions:", body, wf)
            for m in uses_re.finditer(body):
                self.assertRegex(m.group(1), sha_re, f"unpinned action {m.group(1)} in {wf}")

    def test_every_python_function_has_a_docstring(self):
        """Verify every module, class, and public function in scripts/, tests/, and fuzz/ has a docstring."""
        files = [path for folder in ("scripts", "tests", "fuzz") for path in sorted((ROOT / folder).glob("*.py"))]
        self.assertNotEqual(files, [])
        missing = [fault for path in files for fault in without_docstring(path)]
        self.assertEqual(missing, [], f"Missing Python docstrings: {missing}")


if __name__ == "__main__":
    unittest.main()
