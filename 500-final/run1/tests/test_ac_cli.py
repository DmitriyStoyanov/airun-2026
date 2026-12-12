"""CLI acceptance tests: AC-21, AC-22, AC-23, AC-24, AC-25, AC-26. Written from spec.md only.

AC-27 (exit 1 on unexpected error) and AC-31 (Python 3.11 stdlib only, non-behavioural) have no test here;
see the report.
"""
import pytest

H4 = ["timestamp", "level", "service", "message"]
HDR_OUT = ["level", "service", "message", "count", "first_seen", "last_seen"]


def test_ac_21_help_exits_0_and_prints_usage(run_cli):
    """AC-21: -h/--help prints usage and exits 0 (checked on both streams, stream not fixed by spec)."""
    for flag in ("-h", "--help"):
        res = run_cli(flag)
        assert res.returncode == 0, res.stderr
        assert "usage" in (res.stdout + res.stderr).lower()


def test_ac_21_one_positional_argument_exits_2(run_cli, write_csv, tmp_path):
    """AC-21: exactly two positional arguments are required; one is bad usage, exit 2."""
    inp = write_csv("in.csv", [H4, ["2026-12-01T10:00:00Z", "info", "cart-api", "ok"]])
    out = tmp_path / "out.csv"
    res = run_cli(inp)
    assert res.returncode == 2
    assert res.stderr.strip() != ""
    assert not out.exists()


def test_ac_21_three_positional_arguments_exits_2(run_cli, write_csv, tmp_path):
    """AC-21: exactly two positional arguments are required; three is bad usage, exit 2."""
    inp = write_csv("in.csv", [H4, ["2026-12-01T10:00:00Z", "info", "cart-api", "ok"]])
    out = tmp_path / "out.csv"
    extra = tmp_path / "extra.csv"
    res = run_cli(inp, out, extra)
    assert res.returncode == 2
    assert res.stderr.strip() != ""
    assert not out.exists()


def test_ac_21_unknown_flag_exits_2(run_cli, write_csv, tmp_path):
    """AC-21: no flags other than -h/--help and --min-count are accepted; an unknown flag exits 2."""
    inp = write_csv("in.csv", [H4, ["2026-12-01T10:00:00Z", "info", "cart-api", "ok"]])
    out = tmp_path / "out.csv"
    res = run_cli("--verbose", inp, out)
    assert res.returncode == 2
    assert res.stderr.strip() != ""
    assert not out.exists()


def test_ac_22_min_count_keeps_only_groups_at_or_above_n_and_count_unchanged(run_cli, write_csv, read_rows, tmp_path):
    """AC-22: with --min-count N only groups with count >= N are written; the count column is unchanged."""
    rows = [H4]
    minute = 0
    for level, msg, n in [("error", "x", 3), ("warn", "y", 2), ("info", "z", 1)]:
        for _ in range(n):
            rows.append([f"2026-12-01T10:{minute:02d}:00Z", level, "cart-api", msg])
            minute += 1
    inp = write_csv("in.csv", rows)

    out2 = tmp_path / "out2.csv"
    res = run_cli("--min-count", "2", inp, out2)
    assert res.returncode == 0, res.stderr
    assert read_rows(out2) == [
        HDR_OUT,
        ["error", "cart-api", "x", "3", "2026-12-01T10:00:00Z", "2026-12-01T10:02:00Z"],
        ["warn", "cart-api", "y", "2", "2026-12-01T10:03:00Z", "2026-12-01T10:04:00Z"],
    ]

    out3 = tmp_path / "out3.csv"
    res = run_cli("--min-count", "3", inp, out3)
    assert res.returncode == 0, res.stderr
    assert read_rows(out3) == [
        HDR_OUT,
        ["error", "cart-api", "x", "3", "2026-12-01T10:00:00Z", "2026-12-01T10:02:00Z"],
    ]


def test_ac_23_min_count_no_group_passes_gives_header_only_exit_0(run_cli, write_csv, read_rows, tmp_path):
    """AC-23: with --min-count where no group passes, the output is the header only and exit is 0."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "info", "cart-api", "a"],
        ["2026-12-01T10:01:00Z", "info", "cart-api", "b"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli("--min-count", "5", inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [HDR_OUT]


@pytest.mark.parametrize("bad", ["0", "-1", "abc", "2.5", ""], ids=["zero", "negative", "word", "float", "empty"])
def test_ac_24_min_count_invalid_value_exits_2_no_output(bad, run_cli, write_csv, tmp_path):
    """AC-24: --min-count with N < 1 or a non-integer gives an error on stderr, exit 2, and no output written."""
    inp = write_csv("in.csv", [H4, ["2026-12-01T10:00:00Z", "info", "cart-api", "a"]])
    out = tmp_path / "out.csv"
    res = run_cli("--min-count", bad, inp, out)
    assert res.returncode == 2
    assert res.stderr.strip() != ""
    assert not out.exists()


def test_ac_24_min_count_missing_value_exits_2_no_output(run_cli, write_csv, tmp_path):
    """AC-24: --min-count with a missing value gives an error on stderr, exit 2, and no output written."""
    inp = write_csv("in.csv", [H4, ["2026-12-01T10:00:00Z", "info", "cart-api", "a"]])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out, "--min-count")
    assert res.returncode == 2
    assert res.stderr.strip() != ""
    assert not out.exists()


def test_ac_25_warnings_do_not_change_with_min_count(run_cli, write_csv, stderr_lines, tmp_path):
    """AC-25: warnings are computed on all input rows, so --min-count does not change the warning output."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "error", "cart-api", "x"],
        ["2026-12-01T10:01:00Z", "error", "cart-api", "x"],
        ["2026-12-01T10:02:00Z", "error", "cart-api", "x"],
        ["bogus", "info", "cart-api", "y"],
        ["", "warn", "cart-api", "w"],
    ])
    out_plain = tmp_path / "plain.csv"
    out_filtered = tmp_path / "filtered.csv"
    plain = run_cli(inp, out_plain)
    filtered = run_cli("--min-count", "2", inp, out_filtered)
    assert plain.returncode == 0, plain.stderr
    assert filtered.returncode == 0, filtered.stderr
    plain_warn = stderr_lines(plain.stderr)
    filtered_warn = stderr_lines(filtered.stderr)
    assert len(plain_warn) == 1
    assert "2" in plain_warn[0]
    assert filtered_warn == plain_warn


def test_ac_26_successful_run_with_warnings_exits_0(run_cli, write_csv, tmp_path):
    """AC-26: a successful run exits 0, and warnings are allowed (malformed timestamp present)."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "info", "cart-api", "ok"],
        ["not-a-timestamp", "info", "cart-api", "ok"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert out.exists()
