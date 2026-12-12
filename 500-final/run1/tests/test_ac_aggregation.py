"""Grouping and aggregation acceptance tests: AC-13, AC-14, AC-15, AC-16. Written from spec.md only."""

H4 = ["timestamp", "level", "service", "message"]
HDR_OUT = ["level", "service", "message", "count", "first_seen", "last_seen"]


def test_ac_13_group_key_is_level_service_message(run_cli, write_csv, read_rows, tmp_path):
    """AC-13: group key is (normalised level, normalised service, normalised message); only identical keys merge."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "error", "cart-api", "timeout"],
        ["2026-12-01T10:01:00Z", "error", "cart-api", "timeout"],
        ["2026-12-01T10:02:00Z", "warn", "cart-api", "timeout"],
        ["2026-12-01T10:03:00Z", "error", "inventory-api", "timeout"],
        ["2026-12-01T10:04:00Z", "error", "cart-api", "timeout!"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["error", "cart-api", "timeout", "2", "2026-12-01T10:00:00Z", "2026-12-01T10:01:00Z"],
        ["error", "cart-api", "timeout!", "1", "2026-12-01T10:04:00Z", "2026-12-01T10:04:00Z"],
        ["error", "inventory-api", "timeout", "1", "2026-12-01T10:03:00Z", "2026-12-01T10:03:00Z"],
        ["warn", "cart-api", "timeout", "1", "2026-12-01T10:02:00Z", "2026-12-01T10:02:00Z"],
    ]


def test_ac_14_count_includes_rows_with_malformed_timestamp(run_cli, write_csv, read_rows, tmp_path):
    """AC-14: count is the number of rows in the group, including rows whose timestamp is malformed or empty."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "error", "cart-api", "retry"],
        ["not-a-timestamp", "error", "cart-api", "retry"],
        ["", "error", "cart-api", "retry"],
        ["2026-12-01T10:05:00Z", "error", "cart-api", "retry"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["error", "cart-api", "retry", "4", "2026-12-01T10:00:00Z", "2026-12-01T10:05:00Z"],
    ]


def test_ac_15_first_and_last_seen_compared_as_instants_not_strings(run_cli, write_csv, read_rows, tmp_path):
    """AC-15: first_seen/last_seen are the earliest/latest valid timestamps compared as parsed instants.

    Assumption flagged in report: a non-UTC offset (+02:00) parses as ISO 8601, which the spec's
    'compared as parsed instants' presupposes. Instants: 12:00+02:00 = 10:00Z (earliest), 10:30Z (latest).
    String comparison would pick the opposite rows.
    """
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T12:00:00+02:00", "info", "cart-api", "sync"],
        ["2026-12-01T10:30:00Z", "info", "cart-api", "sync"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["info", "cart-api", "sync", "2", "2026-12-01T12:00:00+02:00", "2026-12-01T10:30:00Z"],
    ]


def test_ac_16_group_without_valid_timestamp_has_empty_first_and_last_seen(run_cli, write_csv, read_rows, tmp_path):
    """AC-16: a group with no valid timestamp has empty first_seen and last_seen (the group is still written)."""
    inp = write_csv("in.csv", [
        H4,
        ["bogus", "warn", "identity-service", "token expired"],
        ["", "warn", "identity-service", "token expired"],
        ["2026-12-01T10:00:00Z", "info", "identity-service", "login"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["warn", "identity-service", "token expired", "2", "", ""],
        ["info", "identity-service", "login", "1", "2026-12-01T10:00:00Z", "2026-12-01T10:00:00Z"],
    ]
