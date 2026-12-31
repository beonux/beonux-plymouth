# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Made-up input for the checks that read a theme: they refuse it in words, or it is sound."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import re
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check-plymouth.py"
SPEC = importlib.util.spec_from_file_location("check_plymouth", SCRIPT)
plymouth = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(plymouth)

try:
    import atheris
except ImportError:
    atheris = None


def accepted(checks: object, *words: object) -> object:
    """What a check returns, or None when it refused in words. Any other end is a fault."""
    with contextlib.redirect_stderr(io.StringIO()) as said:
        try:
            return checks(*words) or True
        except SystemExit:
            assert "ERROR: " in said.getvalue()
            return None


def check(data: bytes) -> None:
    """The input is once a script and once a picture."""
    text = data.decode("utf-8", errors="replace")
    if accepted(plymouth.check_script, plymouth.ROOT / "a.script", text):
        used = re.findall(r"Plymouth\.(\w+)", re.sub(r"//.*", "", text))
        assert set(used) <= plymouth.CALLS
    with tempfile.NamedTemporaryFile(dir=plymouth.ROOT, prefix=".fuzz-", suffix=".png") as picture:
        picture.write(data)
        picture.flush()
        size = accepted(plymouth.png_size, Path(picture.name))
    assert (size is None) or data.startswith(plymouth.PNG_SIG)


def main() -> None:
    """Hand the check to the fuzzer, when it is here."""
    if atheris is None:
        return
    atheris.Setup(sys.argv, check)
    atheris.Fuzz()


if __name__ == "__main__":
    main()
