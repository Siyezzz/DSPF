import csv
import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from decimal import localcontext
from pathlib import Path

from src.style_snapshot import snapshot


PROJECT = Path(__file__).resolve().parents[1]
HEADERS = ["Date", "SMALL LoBM", "ME1 BM2", "SMALL HiBM", "BIG LoBM", "ME2 BM2", "BIG HiBM"]


class SnapshotTests(unittest.TestCase):
    def setUp(self) -> None:
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.source = Path(self.directory.name) / "portfolios.csv"
        self.source.write_bytes((PROJECT / "tests" / "fixtures" / "portfolios.csv").read_bytes())
        self.rows = [["2020-01", "5", "4", "2", "1", "2", "2"], ["2020-02", "4", "3", "3", "5", "4", "3"]]

    def write_rows(self, rows: list[list[str]], headers: list[str] | None = None) -> None:
        with self.source.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(HEADERS if headers is None else headers)
            writer.writerows(rows)

    def cli(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(PROJECT / "src" / "style_snapshot.py"), *arguments],
            cwd=PROJECT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
            timeout=10,
        )

    def test_hand_calculated_packet_and_negative_but_improving_spread(self) -> None:
        original = self.source.read_bytes()
        result = snapshot(self.source, "2020-02")
        self.assertEqual(
            set(result),
            {"schema_version", "source", "requested_month", "previous_month", "observations", "spread_changes", "limitations"},
        )
        self.assertEqual(result["requested_month"], "2020-02")
        self.assertEqual(result["previous_month"], "2020-01")
        self.assertEqual(
            result["source"],
            {"file": "portfolios.csv", "sha256": hashlib.sha256(original).hexdigest()},
        )
        self.assertEqual(
            result["observations"],
            [
                {
                    "month": "2020-01",
                    "csv_line": 2,
                    "values": {"SMALL LoBM": "5", "ME1 BM2": "4", "SMALL HiBM": "2", "BIG LoBM": "1", "ME2 BM2": "2", "BIG HiBM": "2"},
                    "spreads": {"small": "-3", "big": "1"},
                },
                {
                    "month": "2020-02",
                    "csv_line": 3,
                    "values": {"SMALL LoBM": "4", "ME1 BM2": "3", "SMALL HiBM": "3", "BIG LoBM": "5", "ME2 BM2": "4", "BIG HiBM": "3"},
                    "spreads": {"small": "-1", "big": "-2"},
                },
            ],
        )
        self.assertEqual(result["spread_changes"], {"small": "2", "big": "-3"})
        saved = json.loads((PROJECT / "examples" / "synthetic-2020-02.json").read_text(encoding="utf-8"))
        self.assertEqual(result, saved)
        self.assertEqual(self.source.read_bytes(), original)

    def test_arithmetic_is_exact_beyond_default_precision(self) -> None:
        for row in self.rows:
            row[1] = "10000000000000000000000000000.00000000000000000001"
        self.rows[0][3] = "10000000000000000000000000000.00000000000000000003"
        self.rows[1][3] = "10000000000000000000000000000.00000000000000000006"
        self.rows[1][4] = "-99999999999999999999999999999.99"
        self.rows[1][6] = "0.01"
        self.write_rows(self.rows)
        with localcontext() as context:
            context.prec = 2
            result = snapshot(self.source, "2020-02")
            self.assertEqual(context.prec, 2)
        self.assertEqual(result["observations"][0]["spreads"]["small"], "0.00000000000000000002")
        self.assertEqual(result["observations"][1]["spreads"]["small"], "0.00000000000000000005")
        self.assertEqual(result["spread_changes"]["small"], "0.00000000000000000003")
        self.assertEqual(result["observations"][1]["spreads"]["big"], "100000000000000000000000000000.00")
        self.assertEqual(result["spread_changes"]["big"], "99999999999999999999999999999.00")

    def test_january_uses_previous_december(self) -> None:
        self.rows[0][0] = "2019-12"
        self.rows[1][0] = "2020-01"
        self.write_rows(self.rows)
        result = snapshot(self.source, "2020-01")
        self.assertEqual(result["previous_month"], "2019-12")
        self.assertEqual(result["spread_changes"], {"small": "2", "big": "-3"})

    def test_missing_calendar_month_is_not_replaced_by_older_row(self) -> None:
        for rows in (self.rows[:1], self.rows[1:], [["2019-12", *self.rows[0][1:]], self.rows[1]]):
            with self.subTest(rows=rows):
                self.write_rows(rows)
                with self.assertRaisesRegex(ValueError, "missing observation month"):
                    snapshot(self.source, "2020-02")

    def test_future_values_do_not_enter_calculations_but_change_digest(self) -> None:
        baseline = snapshot(self.source, "2020-02")
        future_rows = [
            ["2020-03", "99999999999999999999999999", "0", "-99999999999999999999999999", "0", "0", "0"],
            ["2020-04", "not-selected", "NaN", "Infinity", "1e9", "", "NA"],
        ]
        self.write_rows(self.rows + future_rows)
        result = snapshot(self.source, "2020-02")
        self.assertEqual(result["observations"], baseline["observations"])
        self.assertEqual(result["spread_changes"], baseline["spread_changes"])
        self.assertNotEqual(result["source"]["sha256"], baseline["source"]["sha256"])

    def test_bom_reordered_columns_extra_field_and_physical_lines(self) -> None:
        stream = io.StringIO(newline="")
        writer = csv.writer(stream)
        writer.writerow([*reversed(HEADERS), "note"])
        writer.writerow([*reversed(self.rows[1]), "two\nlines"])
        writer.writerow([])
        writer.writerow([*reversed(self.rows[0]), "prior"])
        self.source.write_bytes(stream.getvalue().encode("utf-8-sig"))
        result = snapshot(self.source, "2020-02")
        self.assertEqual([item["csv_line"] for item in result["observations"]], [5, 2])
        self.assertEqual(result["spread_changes"], {"small": "2", "big": "-3"})

    def test_signed_whitespace_padded_values_preserve_decimal_scale(self) -> None:
        self.rows[1][1] = " +004.00 "
        self.rows[1][3] = "3.000"
        self.write_rows(self.rows)
        result = snapshot(self.source, "2020-02")
        self.assertEqual(result["observations"][1]["values"]["SMALL LoBM"], "4.00")
        self.assertEqual(result["observations"][1]["spreads"]["small"], "-1.000")

    def test_missing_duplicate_or_blank_headers_are_rejected(self) -> None:
        cases = (
            HEADERS[:2] + HEADERS[3:],
            HEADERS + ["Date"],
            HEADERS + ["extra", "extra"],
            HEADERS + [" "],
            [],
        )
        for headers in cases:
            with self.subTest(headers=headers):
                self.write_rows([], headers)
                with self.assertRaises(ValueError):
                    snapshot(self.source, "2020-02")

    def test_duplicate_dates_are_rejected_even_outside_selected_periods(self) -> None:
        for month in ("2019-01", "2020-01", "2020-02", "2020-03"):
            with self.subTest(month=month):
                duplicate = [month, "1", "1", "1", "1", "1", "1"]
                self.write_rows(self.rows + [duplicate, duplicate])
                with self.assertRaisesRegex(ValueError, "duplicate observation month"):
                    snapshot(self.source, "2020-02")

    def test_invalid_requested_or_source_months_are_rejected(self) -> None:
        for month in ("2020-2", "2020-00", "2020-13", "0000-12", "2020-01-01", " 2020-02", "0001-01"):
            with self.subTest(requested=month):
                with self.assertRaises(ValueError):
                    snapshot(self.source, month)
        for month in ("2020-2", "2020-13", "0000-01", "not-a-month"):
            with self.subTest(source_month=month):
                self.write_rows(self.rows + [[month, "1", "1", "1", "1", "1", "1"]])
                with self.assertRaises(ValueError):
                    snapshot(self.source, "2020-02")

    def test_invalid_selected_financial_values_are_rejected(self) -> None:
        for value in ("", "NA", "NaN", "Infinity", "1e2", "1_000", "--1", ".5", "1.", "1,2", "9\n9"):
            with self.subTest(value=value):
                rows = [row.copy() for row in self.rows]
                rows[1][1] = value
                self.write_rows(rows)
                with self.assertRaisesRegex(ValueError, "expected a decimal return"):
                    snapshot(self.source, "2020-02")
        for column in range(1, 7):
            with self.subTest(column=column):
                rows = [row.copy() for row in self.rows]
                rows[0][column] = "NaN"
                self.write_rows(rows)
                with self.assertRaisesRegex(ValueError, "expected a decimal return"):
                    snapshot(self.source, "2020-02")

    def test_malformed_nonblank_rows_are_rejected(self) -> None:
        for row in (self.rows[0][:-1], self.rows[0] + ["extra"], [""] * 7):
            with self.subTest(row=row):
                self.write_rows(self.rows + [row])
                with self.assertRaises(ValueError):
                    snapshot(self.source, "2020-02")
        self.source.write_text(','.join(HEADERS) + '\n"unterminated', encoding="utf-8")
        with self.assertRaises(csv.Error):
            snapshot(self.source, "2020-02")

    def test_successful_cli_is_repeatable_json(self) -> None:
        first = self.cli(str(self.source), "2020-02")
        second = self.cli(str(self.source), "2020-02")
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(first.stderr, "")
        self.assertEqual(second.stderr, "")
        self.assertEqual(first.stdout, second.stdout)
        self.assertEqual(json.loads(first.stdout), snapshot(self.source, "2020-02"))

    def test_failed_cli_has_no_success_packet(self) -> None:
        missing = Path(self.directory.name) / "missing.csv"
        for arguments in ((), (str(missing), "2020-02"), (str(self.source), "2020-13"), (str(self.source), "2020-03")):
            with self.subTest(arguments=arguments):
                result = self.cli(*arguments)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("error:", result.stderr)
                self.assertEqual(result.stdout, "")
        for raw in (b"\xff", b'Date\n"unterminated'):
            with self.subTest(raw=raw):
                self.source.write_bytes(raw)
                result = self.cli(str(self.source), "2020-02")
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("error:", result.stderr)
                self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
