"""Shared fixtures for the logsum behavioural suite.

Written from /tmp/500-run1/spec-only/spec.md and ac-list.md only.
"""
import csv
import io
import os
import subprocess
import sys

import pytest


@pytest.fixture
def run_cli():
    """Run the CLI as a subprocess: python -m src.logsum *args, from LOGSUM_REPO."""

    def _run(*args, cwd=None):
        return subprocess.run(
            [sys.executable, "-m", "src.logsum", *[str(a) for a in args]],
            cwd=cwd if cwd is not None else os.environ["LOGSUM_REPO"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    return _run


@pytest.fixture
def write_csv(tmp_path):
    """Write an input CSV into tmp_path and return its Path.

    content: a str is written verbatim (use for raw/malformed text);
             a list of rows is written with the csv module (proper quoting).
    """

    def _write(name, content):
        path = tmp_path / name
        if isinstance(content, str):
            text = content
        else:
            buf = io.StringIO()
            csv.writer(buf, lineterminator="\n").writerows(content)
            text = buf.getvalue()
        path.write_bytes(text.encode("utf-8"))
        return path

    return _write


@pytest.fixture
def read_rows():
    """Parse a CSV file (UTF-8) into a list of rows with the csv module."""

    def _read(path):
        with open(path, "r", encoding="utf-8", newline="") as fh:
            return list(csv.reader(fh))

    return _read


@pytest.fixture
def stderr_lines():
    """Split stderr into its non-blank lines."""

    def _lines(text):
        return [ln for ln in text.splitlines() if ln.strip()]

    return _lines
