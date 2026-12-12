"""Output-format acceptance tests: AC-17, AC-18, AC-19, AC-20. Written from spec.md only."""

H4 = ["timestamp", "level", "service", "message"]
HDR_OUT = ["level", "service", "message", "count", "first_seen", "last_seen"]


def test_ac_17_output_is_utf8_csv_with_exact_header(run_cli, write_csv, read_rows, tmp_path):
    """AC-17: output is UTF-8 CSV whose header is exactly level,service,message,count,first_seen,last_seen."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00Z", "info", "identity-service", "café ✓ login"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    raw = out.read_bytes()
    first_line = raw.split(b"\n", 1)[0].rstrip(b"\r")
    assert first_line == b"level,service,message,count,first_seen,last_seen"
    raw.decode("utf-8")  # must be valid UTF-8
    assert read_rows(out)[1] == [
        "info", "identity-service", "café ✓ login", "1", "2026-12-01T10:00:00Z", "2026-12-01T10:00:00Z",
    ]


# (level, service, message, count) in the order they should be written out.
_SORT_GROUPS = [
    ("error", "cart-api", "b", 3),
    ("error", "cart-api", "a", 3),
    ("error", "inventory-api", "a", 3),
    ("warn", "cart-api", "a", 3),
    ("error", "cart-api", "c", 2),
    ("info", "cart-api", "z", 1),
]
_EXPECTED_ORDER = [
    ("error", "cart-api", "a", "3"),
    ("error", "cart-api", "b", "3"),
    ("error", "inventory-api", "a", "3"),
    ("warn", "cart-api", "a", "3"),
    ("error", "cart-api", "c", "2"),
    ("info", "cart-api", "z", "1"),
]


def _sort_input_rows():
    rows = []
    minute = 0
    for level, svc, msg, n in _SORT_GROUPS:
        for _ in range(n):
            rows.append([f"2026-12-01T10:{minute:02d}:00Z", level, svc, msg])
            minute += 1
    return rows


def test_ac_18_rows_sorted_by_count_desc_then_level_service_message_asc(run_cli, write_csv, read_rows, tmp_path):
    """AC-18: rows sorted by count descending, then level, service, message ascending."""
    inp = write_csv("in.csv", [H4] + _sort_input_rows())
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    rows = read_rows(out)
    assert rows[0] == HDR_OUT
    assert [tuple(r[:4]) for r in rows[1:]] == _EXPECTED_ORDER


def test_ac_18_same_input_gives_same_bytes_regardless_of_input_row_order(run_cli, write_csv, tmp_path):
    """AC-18: the same input always gives the same bytes (input row order does not matter here, timestamps are distinct)."""
    rows = _sort_input_rows()
    inp_a = write_csv("a.csv", [H4] + rows)
    inp_b = write_csv("b.csv", [H4] + list(reversed(rows)))
    out_a1 = tmp_path / "out_a1.csv"
    out_a2 = tmp_path / "out_a2.csv"
    out_b = tmp_path / "out_b.csv"
    assert run_cli(inp_a, out_a1).returncode == 0
    assert run_cli(inp_a, out_a2).returncode == 0
    assert run_cli(inp_b, out_b).returncode == 0
    assert out_a1.read_bytes() == out_a2.read_bytes()
    assert out_a1.read_bytes() == out_b.read_bytes()


def test_ac_19_first_and_last_seen_written_as_raw_source_text(run_cli, write_csv, read_rows, tmp_path):
    """AC-19: first_seen and last_seen are written exactly as they appear in the source row (no reformatting)."""
    inp = write_csv("in.csv", [
        H4,
        ["2026-12-01T10:00:00+00:00", "info", "cart-api", "offset-text"],
        ["2026-12-01T11:00:00+00:00", "info", "cart-api", "offset-text"],
        ["2026-12-01T10:00:00Z", "info", "cart-api", "zulu-text"],
        ["2026-12-01T10:00:00", "info", "cart-api", "naive-text"],
    ])
    out = tmp_path / "out.csv"
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    by_msg = {r[2]: r for r in read_rows(out)[1:]}
    assert by_msg["offset-text"][4] == "2026-12-01T10:00:00+00:00"
    assert by_msg["offset-text"][5] == "2026-12-01T11:00:00+00:00"
    assert by_msg["zulu-text"][4] == "2026-12-01T10:00:00Z"
    assert by_msg["zulu-text"][5] == "2026-12-01T10:00:00Z"
    assert by_msg["naive-text"][4] == "2026-12-01T10:00:00"
    assert by_msg["naive-text"][5] == "2026-12-01T10:00:00"


def test_ac_20_existing_output_file_is_overwritten(run_cli, write_csv, read_rows, tmp_path):
    """AC-20: an existing output file is overwritten with the new output."""
    inp = write_csv("in.csv", [H4, ["2026-12-01T10:00:00Z", "info", "cart-api", "ok"]])
    out = tmp_path / "out.csv"
    out.write_text("stale,old,content\nthis should vanish\n", encoding="utf-8")
    res = run_cli(inp, out)
    assert res.returncode == 0, res.stderr
    assert read_rows(out) == [
        HDR_OUT,
        ["info", "cart-api", "ok", "1", "2026-12-01T10:00:00Z", "2026-12-01T10:00:00Z"],
    ]
    assert b"stale" not in out.read_bytes()
