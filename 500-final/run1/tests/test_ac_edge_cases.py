"""Edge-case acceptance tests: AC-2, AC-3, AC-4, AC-5, AC-6, AC-7, AC-8. Written from spec.md only."""
import os

import pytest

H4 = ["timestamp", "level", "service", "message"]
HDR_OUT = ["level", "service", "message", "count", "first_seen", "last_seen"]


def test_ac_2_empty_service_and_message_are_kept_and_part_of_key(run_cli, write_csv, read_rows, tmp_path):
    """AC-2: rows with an empty service or message are kept; the empty string is part of the group key."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "error", "", "timeout"],
        ["2026-12-01T10:01:00Z", "error", "cart-api", ""],
        ["2026-12-01T10:02:00Z", "error", "", ""],
        ["2026-12-01T10:03:00Z", "error", "", "timeout"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["error", "", "timeout", "2", "2026-12-01T10:00:00Z", "2026-12-01T10:03:00Z"],
        ["error", "", "", "1", "2026-12-01T10:02:00Z", "2026-12-01T10:02:00Z"],
        ["error", "cart-api", "", "1", "2026-12-01T10:01:00Z", "2026-12-01T10:01:00Z"],
    ]


def test_ac_3_malformed_timestamp_counted_ignored_for_seen_and_one_warning(run_cli, write_csv, read_rows, stderr_lines, tmp_path):
    """AC-3: malformed or empty timestamp rows are kept and counted, ignored for first/last_seen,
    and produce one stderr warning line per run that includes the number of such rows (2 here)."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "error", "cart-api", "retry"],
        ["not-a-timestamp", "error", "cart-api", "retry"],
        ["", "error", "cart-api", "retry"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["error", "cart-api", "retry", "3", "2026-12-01T10:00:00Z", "2026-12-01T10:00:00Z"],
    ]
    lines = stderr_lines(res.stderr)
    assert len(lines) == 1, lines
    assert "2" in lines[0]


def test_ac_4_short_rows_skipped_and_counted_in_one_warning(run_cli, write_csv, read_rows, stderr_lines, tmp_path):
    """AC-4: a row with fewer fields than the header is skipped; one stderr warning gives the number skipped (2 here)."""
    inp = write_csv("in.csv", [
        ["timestamp", "level", "service", "message", "region"],
        ["2026-12-01T10:00:00Z", "error", "cart-api", "retry", "eu"],
        ["2026-12-01T10:01:00Z", "error", "cart-api", "retry"],
        ["2026-12-01T10:02:00Z", "error"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["error", "cart-api", "retry", "1", "2026-12-01T10:00:00Z", "2026-12-01T10:00:00Z"],
    ]
    lines = stderr_lines(res.stderr)
    assert len(lines) == 1, lines
    assert "2" in lines[0]


def test_ac_5_header_only_gives_header_only_output_exit_0(run_cli, write_csv, read_rows, tmp_path):
    """AC-5: a header-only input produces a header-only output and exit 0."""
    inp = write_csv("in.csv", [H4])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [HDR_OUT]


_MISSING_CASES = {
    "timestamp": ["level", "service", "message"],
    "level": ["timestamp", "service", "message"],
    "service": ["timestamp", "level", "message"],
    "message": ["timestamp", "level", "service"],
}


@pytest.mark.parametrize("missing", list(_MISSING_CASES))
def test_ac_6_header_missing_required_column_exits_2_no_output(missing, run_cli, write_csv, tmp_path):
    """AC-6: a header missing a required column (timestamp/level/service/message) gives an error, exit 2, no output."""
    header = _MISSING_CASES[missing]
    values = {"timestamp": "2026-12-01T10:00:00Z", "level": "error", "service": "cart-api", "message": "x"}
    inp = write_csv("in.csv", [header, [values[c] for c in header]])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 2
    assert res.stderr.strip() != ""
    assert not out.exists()


def test_ac_6_zero_byte_input_exits_2_no_output(run_cli, write_csv, tmp_path):
    """AC-6: a zero-byte input gives an error on stderr, exit 2, and no output written."""
    inp = write_csv("empty.csv", "")
    assert inp.stat().st_size == 0
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 2
    assert res.stderr.strip() != ""
    assert not out.exists()


def test_ac_7_missing_input_exits_2(run_cli, tmp_path):
    """AC-7: an input file that is missing gives an error on stderr and exit 2."""
    inp = tmp_path / "does-not-exist.csv"
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 2
    assert res.stderr.strip() != ""
    assert not out.exists()


@pytest.mark.skipif(hasattr(os, "geteuid") and os.geteuid() == 0,
                    reason="root can read mode-000 files, so unreadability cannot be produced")
def test_ac_7_unreadable_input_exits_2(run_cli, write_csv, tmp_path):
    """AC-7: an input file that is unreadable gives an error on stderr and exit 2."""
    inp = write_csv("in.csv", [H4, ["2026-12-01T10:00:00Z", "info", "cart-api", "ok"]])
    out = tmp_path / "out.csv"
    inp.chmod(0o000)
    try:
        res = run_cli(inp, out)
    finally:
        inp.chmod(0o644)
    assert res.returncode == 2
    assert res.stderr.strip() != ""
    assert not out.exists()


def test_ac_8_output_path_equal_to_input_refused_before_reading(run_cli, write_csv):
    """AC-8: an output path equal to the input path is refused with exit 2, and the input is left unchanged."""
    inp = write_csv("in.csv", [H4, ["2026-12-01T10:00:00Z", "info", "cart-api", "ok"]])
    before = inp.read_bytes()
    res = run_cli(inp, inp)
    assert res.returncode == 2
    assert res.stderr.strip() != ""
    assert inp.read_bytes() == before
