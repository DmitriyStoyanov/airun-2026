"""Normalisation acceptance tests: AC-1, AC-10, AC-11, AC-12. Written from spec.md only."""

H4 = ["timestamp", "level", "service", "message"]
HDR_OUT = ["level", "service", "message", "count", "first_seen", "last_seen"]


def test_ac_1_empty_or_whitespace_level_becomes_unknown(run_cli, write_csv, read_rows, tmp_path):
    """AC-1: a level that is empty or whitespace-only is kept and written as 'unknown'."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "", "cart-api", "empty level"],
        ["2026-12-01T10:01:00Z", "   ", "cart-api", "blank level"],
        ["2026-12-01T10:02:00Z", "\t", "cart-api", "tab level"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["unknown", "cart-api", "blank level", "1", "2026-12-01T10:01:00Z", "2026-12-01T10:01:00Z"],
        ["unknown", "cart-api", "empty level", "1", "2026-12-01T10:00:00Z", "2026-12-01T10:00:00Z"],
        ["unknown", "cart-api", "tab level", "1", "2026-12-01T10:02:00Z", "2026-12-01T10:02:00Z"],
    ]


def test_ac_10_level_stripped_and_lowercased_for_grouping_and_output(run_cli, write_csv, read_rows, tmp_path):
    """AC-10: normalised level is surrounding whitespace stripped and lowercased; 'ERROR', ' error ', 'Error' are one group."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "ERROR", "cart-api", "db timeout"],
        ["2026-12-01T10:01:00Z", " error ", "cart-api", "db timeout"],
        ["2026-12-01T10:02:00Z", "Error", "cart-api", "db timeout"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["error", "cart-api", "db timeout", "3", "2026-12-01T10:00:00Z", "2026-12-01T10:02:00Z"],
    ]


def test_ac_11_service_case_is_kept_so_case_variants_are_different_groups(run_cli, write_csv, read_rows, tmp_path):
    """AC-11: service keeps its case; 'Cart-API' and 'cart-api' are different services (different groups)."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "info", "Cart-API", "health ok"],
        ["2026-12-01T10:01:00Z", "info", "cart-api", "health ok"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["info", "Cart-API", "health ok", "1", "2026-12-01T10:00:00Z", "2026-12-01T10:00:00Z"],
        ["info", "cart-api", "health ok", "1", "2026-12-01T10:01:00Z", "2026-12-01T10:01:00Z"],
    ]


def test_ac_11_service_surrounding_whitespace_is_ignored_for_grouping(run_cli, write_csv, read_rows, tmp_path):
    """AC-11: service surrounding whitespace is stripped for the group key, so ' cart-api' and 'cart-api' form one group.

    Only the grouping is asserted here; the spec applies the written-value normalisation to level and message.
    """
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "info", " cart-api", "health ok"],
        ["2026-12-01T10:01:00Z", "info", "cart-api", "health ok"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    rows = read_rows(out)
    assert len(rows) == 2, rows
    assert rows[1][0] == "info"
    assert rows[1][2] == "health ok"
    assert rows[1][3] == "2"


def test_ac_12_message_whitespace_collapsed_case_kept_digits_not_masked(run_cli, write_csv, read_rows, tmp_path):
    """AC-12: message is stripped, internal whitespace runs collapse to one space, case is kept, digits are not masked."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "error", "cart-api", "  order   17\tfailed  "],
        ["2026-12-01T10:01:00Z", "error", "cart-api", "order 17 failed"],
        ["2026-12-01T10:02:00Z", "error", "cart-api", "order\n17  failed"],
        ["2026-12-01T10:03:00Z", "error", "cart-api", "order 18 failed"],
        ["2026-12-01T10:04:00Z", "error", "cart-api", "Order 17 failed"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["error", "cart-api", "order 17 failed", "3", "2026-12-01T10:00:00Z", "2026-12-01T10:02:00Z"],
        ["error", "cart-api", "Order 17 failed", "1", "2026-12-01T10:04:00Z", "2026-12-01T10:04:00Z"],
        ["error", "cart-api", "order 18 failed", "1", "2026-12-01T10:03:00Z", "2026-12-01T10:03:00Z"],
    ]
