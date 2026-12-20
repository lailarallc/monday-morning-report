"""Demo golden lock — monday-morning-report.

The demo deliverable is the committed openpyxl workbook
``output/monday-morning-report.xlsx``. This byte-locks it and asserts the
properties the 07-31 audit cared about:

- The Playfair-Display heading fonts actually stick (the audit flagged a
  regression where the "bold" font had silently reverted). Asserted on BOTH the
  committed workbook AND a freshly generated one — the stated acceptance was
  "assert generated-workbook fonts in a test".
- The three revenue tiers are present (the demo's tier chooser).

If the SHA moves, STOP: the deliverable changed.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

import openpyxl
import pytest

ROOT = Path(__file__).resolve().parent
XLSX = ROOT / "output" / "monday-morning-report.xlsx"

GOLDEN_SHA256 = "c6a34518eda5303ac902661e651cbe5ced040e25dabfd0a67994391f7fd1d9cf"

# Heading cells that must render in Playfair Display (the brand serif).
PLAYFAIR_HEADINGS = [("Setup", "A1"), ("This Week", "A1"), ("Where to Find These", "A1")]


def test_workbook_sha256():
    digest = hashlib.sha256(XLSX.read_bytes()).hexdigest()
    assert digest == GOLDEN_SHA256, (
        f"workbook changed (sha256 {digest} != golden {GOLDEN_SHA256}). "
        "A demo golden moved — STOP and report before re-baselining."
    )


def test_committed_workbook_playfair_headings():
    wb = openpyxl.load_workbook(XLSX)
    for sheet, cell in PLAYFAIR_HEADINGS:
        assert wb[sheet][cell].font.name == "Playfair Display", (
            f"{sheet}!{cell} font is {wb[sheet][cell].font.name!r}, not Playfair Display"
        )


def test_committed_workbook_has_three_tiers():
    wb = openpyxl.load_workbook(XLSX)
    ws = wb["_Config"]
    tiers = [ws.cell(row=r, column=1).value for r in range(2, 5)]
    assert all(tiers), "expected 3 tier rows in _Config"
    assert len({t for t in tiers}) == 3


def test_fresh_generate_keeps_playfair(tmp_path, monkeypatch):
    """The Playfair fix must live in generate.py, not just the committed file:
    regenerate and assert the heading fonts are Playfair Display."""
    import generate
    out = tmp_path / "regen.xlsx"
    monkeypatch.setattr(generate, "OUTPUT_PATH", out)
    generate.main()
    wb = openpyxl.load_workbook(out)
    for sheet, cell in PLAYFAIR_HEADINGS:
        assert wb[sheet][cell].font.name == "Playfair Display"
    # tier count preserved
    assert [wb["_Config"].cell(row=r, column=1).value for r in range(2, 5)] == \
        list(__import__("data.metrics", fromlist=["TIER_ORDER"]).TIER_ORDER)


def test_last_week_reads_history_value_columns_not_row_3(tmp_path, monkeypatch):
    """'Last Week (auto)' must read the most recent pasted History week for the
    SAME metric. Row 3 mirrors This Week (so the arrow could never move), and
    History C/E/G are action notes, not values. Metric 1/2/3 -> B/D/F rows 4-54."""
    import generate
    out = tmp_path / "regen.xlsx"
    monkeypatch.setattr(generate, "OUTPUT_PATH", out)
    generate.main()
    tw = openpyxl.load_workbook(out)["This Week"]
    for row, col in ((5, "B"), (8, "D"), (11, "F")):
        formula = tw[f"C{row}"].value
        assert f"History!${col}$4:${col}$54" in formula, (row, formula)
        assert "History!B3" not in formula and "History!C3" not in formula, (row, formula)
    # the committed workbook carries the same fix
    committed = openpyxl.load_workbook(XLSX)["This Week"]
    assert [committed[f"C{r}"].value for r in (5, 8, 11)] == \
        [tw[f"C{r}"].value for r in (5, 8, 11)]


def test_history_row3_keeps_blank_metrics_blank():
    """Excel reads a bare reference to an empty cell as 0. History row 3 must
    pass a blank This Week value through as "" so pasting it as values does
    not store a 0 that becomes next week's Last Week."""
    hist = openpyxl.load_workbook(XLSX)["History"]
    for col, src in (("B", "B5"), ("D", "B8"), ("F", "B11")):
        assert hist[f"{col}3"].value == f"=IF('This Week'!{src}=\"\",\"\",'This Week'!{src})"
