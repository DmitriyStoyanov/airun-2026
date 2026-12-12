"""Input-handling acceptance tests: AC-9, AC-28, AC-29, AC-30. Written from spec.md only."""
import pytest

H4 = ["timestamp", "level", "service", "message"]
HDR_OUT = ["level", "service", "message", "count", "first_seen", "last_seen"]


def test_ac_28_extra_columns_ignored_and_columns_read_by_name(run_cli, write_csv, read_rows, tmp_path):
    """AC-28: extra columns are ignored and column order does not matter (read by header name)."""
    inp = write_csv("in.csv", [
        ["message", "region", "service", "timestamp", "level"],
        ["order placed", "eu", "cart-api", "2026-12-01T10:00:00Z", "info"],
        ["order placed", "us", "cart-api", "2026-12-01T11:00:00Z", "INFO"],
        ["disk full", "eu", "inventory-api", "2026-12-01T09:00:00Z", "error"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["info", "cart-api", "order placed", "2", "2026-12-01T10:00:00Z", "2026-12-01T11:00:00Z"],
        ["error", "inventory-api", "disk full", "1", "2026-12-01T09:00:00Z", "2026-12-01T09:00:00Z"],
    ]


@pytest.mark.parametrize("tz", ["UTC", "America/New_York", "Asia/Tokyo"])
def test_ac_29_timestamp_without_zone_is_treated_as_utc(tz, monkeypatch, run_cli, write_csv, read_rows, tmp_path):
    """AC-29: a timestamp without a zone is treated as UTC (independent of the local TZ).

    Naive 10:00 is UTC-earlier than 12:00Z. If it were read as New York local time it would
    become 15:00Z and flip first/last, so the expected output pins the UTC reading.
    """
    monkeypatch.setenv("TZ", tz)
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00", "info", "cart-api", "tick"],
        ["2026-12-01T12:00:00Z", "info", "cart-api", "tick"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["info", "cart-api", "tick", "2", "2026-12-01T10:00:00", "2026-12-01T12:00:00Z"],
    ]


def test_ac_30_z_and_plus_00_00_offsets_are_both_valid(run_cli, write_csv, read_rows, tmp_path):
    """AC-30: timestamps with 'Z' and with '+00:00' are both accepted as valid.

    If the +00:00 row were treated as invalid, last_seen would be empty for that group.
    """
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "info", "cart-api", "ok"],
        ["2026-12-01T11:00:00+00:00", "info", "cart-api", "ok"],
        ["2026-12-01T08:00:00+00:00", "warn", "cart-api", "slow"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["info", "cart-api", "ok", "2", "2026-12-01T10:00:00Z", "2026-12-01T11:00:00+00:00"],
        ["warn", "cart-api", "slow", "1", "2026-12-01T08:00:00+00:00", "2026-12-01T08:00:00+00:00"],
    ]


def test_ac_9_quoted_commas_and_newlines_parsed_and_output_quoted(run_cli, write_csv, read_rows, tmp_path):
    """AC-9: quoted fields, embedded commas and embedded newlines are parsed correctly, and output is quoted correctly.

    The embedded newline is internal whitespace, so message normalisation collapses it to one space.
    """
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "error", "checkout-service", "payment declined, card ending 4242"],
        ["2026-12-01T10:05:00Z", "error", "checkout-service", "line one\nline two"],
        ["2026-12-01T10:06:00Z", "error", "checkout-service", 'say "no"'],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["error", "checkout-service", "line one line two", "1", "2026-12-01T10:05:00Z", "2026-12-01T10:05:00Z"],
        ["error", "checkout-service", "payment declined, card ending 4242", "1",
         "2026-12-01T10:00:00Z", "2026-12-01T10:00:00Z"],
        ["error", "checkout-service", 'say "no"', "1", "2026-12-01T10:06:00Z", "2026-12-01T10:06:00Z"],
    ]
    raw = out.read_bytes()
    assert b'"payment declined, card ending 4242"' in raw
    assert b'"say ""no"""' in raw
