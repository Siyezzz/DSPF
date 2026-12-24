import copy
import csv
import hashlib
import io
import json
import sys
import unittest
from decimal import Decimal, ROUND_DOWN, localcontext
from pathlib import Path
from unittest.mock import patch


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from analytics import analyze
from style_snapshot import RETURN_COLUMNS


class AnalyticsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.source = Path("portfolios.csv")
        self.rows = [
            ["2020-01", "10", "0", "-5", "5", "0", "0"],
            ["2020-02", "0", "10", "-10", "0", "0", "5"],
            ["2020-03", "5", "0", "10", "-5", "2", "4"],
        ]
        self.request = {
            "month": "2020-03", "units": "percent", "source_label": "Synthetic arithmetic fixture",
            "source_url": "https://example.invalid/synthetic", "retrieved_at": "2020-04-01",
            "portfolio": dict(zip(RETURN_COLUMNS, ("0.10", "0.10", "0.20", "0.30", "0.15", "0.15"))),
            "benchmark": dict(zip(RETURN_COLUMNS, ("0.10", "0.10", "0.10", "0.30", "0.20", "0.20"))),
            "scenarios": [{"name": "Small-Value-Pressure", "shocks": dict(zip(RETURN_COLUMNS, ("-5", "-6", "-10", "-3", "-4", "-6")))}],
            "horizons": [1, 3, 12],
        }

    def raw(self, rows=None, headers=None) -> bytes:
        stream = io.StringIO(newline="")
        writer = csv.writer(stream)
        writer.writerow(["Date", *RETURN_COLUMNS] if headers is None else headers)
        writer.writerows(self.rows if rows is None else rows)
        return stream.getvalue().encode("utf-8")

    def run_analysis(self, request=None, rows=None, raw=None):
        content = self.raw(rows) if raw is None else raw
        with patch.object(Path, "read_bytes", return_value=content) as read:
            result = analyze(self.request if request is None else request, self.source)
        read.assert_called_once_with()
        return result

    def test_weighted_compounding_scenarios_exposures_and_provenance(self) -> None:
        original = copy.deepcopy(self.request)
        result = self.run_analysis()
        metrics = result["metrics"]
        expected = {
            "portfolio.monthly_return": "1.9", "benchmark.monthly_return": "1.2", "active.monthly_return": "0.7",
            "small.spread": "5", "big.spread": "9", "portfolio.small_exposure": "0.4",
            "portfolio.big_exposure": "0.6", "portfolio.value_exposure": "0.35", "portfolio.growth_exposure": "0.4",
            "portfolio.middle_exposure": "0.25", "portfolio.concentration": "0.195",
            "horizon.3.portfolio": "3.16992875", "horizon.3.benchmark": "4.25624", "horizon.3.active": "-1.08631125",
            "scenario.small-value-pressure.portfolio": "-5.5", "scenario.small-value-pressure.benchmark": "-5",
            "scenario.small-value-pressure.active": "-0.5", "portfolio.max_drawdown": "0.25",
        }
        self.assertEqual({key: metrics[key]["value"] for key in expected}, expected)
        self.assertEqual(metrics["portfolio.monthly_return"]["unit"], "%")
        self.assertEqual(metrics["active.monthly_return"]["unit"], "percentage points")
        self.assertEqual(metrics["scenario.small-value-pressure.portfolio"]["unit"], "%")
        self.assertEqual(metrics["scenario.small-value-pressure.active"]["unit"], "percentage points")
        self.assertEqual(result["source"], {
            "file": self.source.name, "sha256": hashlib.sha256(self.raw()).hexdigest(),
            "label": self.request["source_label"], "url": self.request["source_url"], "retrieved_at": self.request["retrieved_at"],
        })
        self.assertEqual([row["portfolio_return"] for row in result["observations"]], ["1.5", "-0.25", "1.9"])
        self.assertEqual(result["observations"][-1]["portfolio_wealth"], "1.0316992875")
        self.assertNotIn("horizon.12.portfolio", metrics)
        self.assertIn("horizon.12.portfolio", {item["metric_id"] for item in result["unavailable"]})
        self.assertTrue(any("publication timing is unknown" in item for item in result["limitations"]))
        self.assertTrue(all(set(metric) == {"value", "unit", "label"} and all(isinstance(value, str) for value in metric.values()) for metric in metrics.values()))
        self.assertEqual(json.loads(json.dumps(result, allow_nan=False)), result)
        self.assertEqual(self.request, original)
        changed = self.run_analysis(rows=self.rows + [["2020-04", *(["999"] * 6)]])
        self.assertEqual(changed["metrics"], metrics)
        self.assertNotEqual(changed["source"]["sha256"], result["source"]["sha256"])

    def test_decimal_units_exact_products_and_ambient_context_independence(self) -> None:
        baseline = self.run_analysis()
        request = copy.deepcopy(self.request)
        request["units"] = "decimal"
        rows = [[row[0], *(format(Decimal(value) / 100, "f") for value in row[1:])] for row in self.rows]
        request["scenarios"][0]["shocks"] = {key: format(Decimal(value) / 100, "f") for key, value in request["scenarios"][0]["shocks"].items()}
        decimal = self.run_analysis(request, rows)
        for units, result in (("percent", baseline), ("decimal", decimal)):
            with self.subTest(units=units):
                limitations = " ".join(result["limitations"])
                self.assertIn(f"Requested {units} units permit compounding", limitations)
                self.assertIn("does not independently verify", limitations)
                self.assertNotIn("Source units block", limitations)
                for metric_id in ("horizon.3.portfolio", "portfolio.max_drawdown", "portfolio.annualized_volatility", "scenario.small-value-pressure.portfolio"):
                    self.assertIn(metric_id, result["metrics"])
                    self.assertNotIn(metric_id, {item["metric_id"] for item in result["unavailable"]})
        for key in ("portfolio.monthly_return", "horizon.3.portfolio", "horizon.3.active", "scenario.small-value-pressure.portfolio", "portfolio.max_drawdown"):
            self.assertEqual(Decimal(decimal["metrics"][key]["value"]) * 100, Decimal(baseline["metrics"][key]["value"]))
        with localcontext() as context:
            context.prec = 2
            context.rounding = ROUND_DOWN
            self.assertEqual(self.run_analysis(), baseline)
            self.assertEqual(context.prec, 2)
            self.assertEqual(context.rounding, ROUND_DOWN)
        precise = copy.deepcopy(self.request)
        precise["portfolio"] = dict.fromkeys(RETURN_COLUMNS, "0")
        precise["portfolio"][RETURN_COLUMNS[0]] = "0.0000000000000000000000000000000000000001"
        precise["portfolio"][RETURN_COLUMNS[1]] = "0.9999999999999999999999999999999999999999"
        rows = [["2020-03", "0.00000000000000000001", "0", "0", "0", "0", "0"]]
        result = self.run_analysis(precise, rows)
        self.assertEqual(result["metrics"]["portfolio.monthly_return"]["value"], "0." + "0" * 59 + "1")

    def test_realized_risk_unit_wealth_and_maximum_trailing_window(self) -> None:
        request = copy.deepcopy(self.request)
        request["portfolio"] = dict.fromkeys(RETURN_COLUMNS, "0")
        request["portfolio"][RETURN_COLUMNS[0]] = "1"
        request["benchmark"] = dict.fromkeys(RETURN_COLUMNS, "0")
        request["benchmark"][RETURN_COLUMNS[1]] = "1"
        rows = [[period, value, "0", "0", "0", "0", "0"] for period, value in (("2020-01", "-10"), ("2020-02", "0"), ("2020-03", "20"))]
        result = self.run_analysis(request, rows)
        self.assertEqual(result["metrics"]["portfolio.max_drawdown"]["value"], "10")
        self.assertEqual([row["portfolio_wealth"] for row in result["observations"]], ["0.9", "0.9", "1.08"])
        volatility = Decimal(result["metrics"]["portfolio.annualized_volatility"]["value"])
        with localcontext() as context:
            context.prec = 50
            self.assertLess(abs(volatility * volatility - Decimal(2800)), Decimal("0.000000000000000000000000000000000000000001"))
        self.assertEqual(result["metrics"]["benchmark.annualized_volatility"]["value"], "0")
        self.assertIn("not a forecast", result["metrics"]["portfolio.annualized_volatility"]["label"])
        request["month"] = "2021-01"
        rows = [[f"2020-{month:02d}", *(["1"] * 6)] for month in range(1, 13)] + [["2021-01", *(["1"] * 6)]]
        rows[0][1:] = ["-50"] * 6
        result = self.run_analysis(request, rows)
        self.assertEqual(len(result["observations"]), 12)
        self.assertEqual(result["observations"][0]["month"], "2020-02")
        self.assertEqual(result["metrics"]["horizon.12.portfolio"]["value"], "12.6825030131969720661201")
        self.assertEqual(result["metrics"]["portfolio.max_drawdown"]["value"], "0")
        self.assertEqual(result["unavailable"], [])

    def test_weight_and_scenario_contracts_reject_silent_coercions(self) -> None:
        for role in ("portfolio", "benchmark"):
            invalid = [
                {**self.request[role], "unknown": "0"},
                {key: value for key, value in self.request[role].items() if key != RETURN_COLUMNS[0]},
                {**self.request[role], RETURN_COLUMNS[0]: "-0.1"},
                {**self.request[role], RETURN_COLUMNS[0]: "0.1000000000000000000000000000000000000001"},
                {**self.request[role], RETURN_COLUMNS[0]: 0.1},
                {**self.request[role], RETURN_COLUMNS[0]: "1e-1"},
            ]
            for allocation in invalid:
                with self.subTest(role=role, allocation=allocation):
                    request = copy.deepcopy(self.request)
                    request[role] = allocation
                    with self.assertRaises(ValueError):
                        self.run_analysis(request)

    def test_total_loss_stays_at_zero_wealth_and_units_preserve_risk(self) -> None:
        request = copy.deepcopy(self.request)
        request["portfolio"] = dict.fromkeys(RETURN_COLUMNS, "0")
        request["portfolio"][RETURN_COLUMNS[0]] = "1"
        rows = [[period, value, "0", "0", "0", "0", "0"] for period, value in (("2020-01", "-100"), ("2020-02", "50"), ("2020-03", "100"))]
        percent = self.run_analysis(request, rows)
        self.assertEqual([row["portfolio_wealth"] for row in percent["observations"]], ["0", "0", "0"])
        self.assertEqual(percent["metrics"]["horizon.3.portfolio"]["value"], "-100")
        self.assertEqual(percent["metrics"]["portfolio.max_drawdown"]["value"], "100")
        request["units"] = "decimal"
        request["scenarios"] = []
        decimal_rows = [[row[0], *(format(Decimal(value) / 100, "f") for value in row[1:])] for row in rows]
        decimal = self.run_analysis(request, decimal_rows)
        with localcontext() as context:
            context.prec = 64
            for metric_id in ("horizon.3.portfolio", "portfolio.max_drawdown", "portfolio.annualized_volatility"):
                        with self.subTest(metric_id=metric_id):
                            difference = Decimal(percent["metrics"][metric_id]["value"]) - 100 * Decimal(decimal["metrics"][metric_id]["value"])
                            self.assertLess(abs(difference), Decimal("1e-46"))
        for name in ("../escape", "two words", "a.b", "-leading", "trailing-", "a--b", "é", ""):
            with self.subTest(name=name):
                request = copy.deepcopy(self.request)
                request["scenarios"][0]["name"] = name
                with self.assertRaisesRegex(ValueError, "slug"):
                    self.run_analysis(request)
        request = copy.deepcopy(self.request)
        request["scenarios"].append(copy.deepcopy(request["scenarios"][0]))
        request["scenarios"][1]["name"] = "small-value-pressure"
        with self.assertRaisesRegex(ValueError, "duplicate scenario"):
            self.run_analysis(request)
        for shocks in ({}, {**self.request["scenarios"][0]["shocks"], "extra": "0"}, {**self.request["scenarios"][0]["shocks"], RETURN_COLUMNS[0]: "NaN"}):
            request = copy.deepcopy(self.request)
            request["scenarios"][0]["shocks"] = shocks
            with self.subTest(shocks=shocks), self.assertRaises(ValueError):
                self.run_analysis(request)
        for horizons in ([], [True], [2], [1, 1], ["3"], None):
            request = {**self.request, "horizons": horizons}
            with self.subTest(horizons=horizons), self.assertRaises(ValueError):
                self.run_analysis(request)

    def test_csv_dates_gaps_and_invalid_financial_tokens(self) -> None:
        for rows in (
            self.rows[:1] + self.rows[2:],
            self.rows + [self.rows[0]],
            self.rows + [["2019-13", *(["0"] * 6)]],
            self.rows + [["2020-3", *(["0"] * 6)]],
            self.rows[:2],
            [self.rows[0][:-1]],
        ):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                self.run_analysis(rows=rows)
        for token in ("NaN", "Infinity", "1e2", ".5", "1.", "", "-99.99", "-99.990", "-999", "-101"):
            rows = copy.deepcopy(self.rows)
            rows[-1][1] = token
            with self.subTest(token=token), self.assertRaises(ValueError):
                self.run_analysis(rows=rows)
        for headers in (["Date", *RETURN_COLUMNS, "extra"], ["Date", *RETURN_COLUMNS[:-1]], ["Date", *RETURN_COLUMNS[:-1], RETURN_COLUMNS[0]]):
            with self.subTest(headers=headers), self.assertRaises(ValueError):
                self.run_analysis(raw=self.raw(headers=headers))
        with self.assertRaisesRegex(ValueError, "malformed CSV"):
            self.run_analysis(raw=self.raw([]) + b'"unterminated')
        for month in ("2020-3", "2020-00", "0000-01", "2020-01-01", None):
            with self.subTest(month=month), self.assertRaises(ValueError):
                self.run_analysis({**self.request, "month": month})
        baseline = self.run_analysis()
        self.assertEqual(self.run_analysis(raw=b"\xef\xbb\xbf" + self.raw())["metrics"], baseline["metrics"])

    def test_source_units_and_short_history_report_unavailable_metrics(self) -> None:
        request = {**self.request, "units": "source", "scenarios": []}
        result = self.run_analysis(request)
        self.assertIn("Source units are undeclared", " ".join(result["limitations"]))
        self.assertNotIn("units permit compounding", " ".join(result["limitations"]))
        self.assertEqual(result["metrics"]["portfolio.monthly_return"]["value"], "1.9")
        self.assertEqual(result["metrics"]["horizon.1.portfolio"]["value"], "1.9")
        self.assertTrue(all("wealth" not in key and "drawdown" not in key for row in result["observations"] for key in row))
        unavailable = {item["metric_id"] for item in result["unavailable"]}
        for key in ("horizon.3.portfolio", "horizon.12.portfolio", "portfolio.max_drawdown", "portfolio.annualized_volatility"):
            self.assertNotIn(key, result["metrics"])
            self.assertIn(key, unavailable)
        with self.assertRaisesRegex(ValueError, "scenarios require"):
            self.run_analysis({**self.request, "units": "source"})
        result = self.run_analysis(rows=self.rows[-1:])
        self.assertNotIn("portfolio.annualized_volatility", result["metrics"])
        self.assertIn("portfolio.annualized_volatility", {item["metric_id"] for item in result["unavailable"]})
        self.assertEqual(result["metrics"]["portfolio.max_drawdown"]["value"], "0")


if __name__ == "__main__":
    unittest.main()
