import unittest
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

from runtime.backtest import research, simulate
from runtime.common import QTError, atomic, digest, load, sha
from runtime.config import read_bars, read_config, validate
from runtime.numerical import produce, verify_bundle
from scripts.demo import create
from scripts.run_demo import run


class NumericalTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.source = Path(create(self.root)["config"])
        self.config, self.data = read_config(self.source)
        self.bars = read_bars(self.data, self.config)

    def test_offline_demo_persists_verified_result_and_preserves_existing_project(self):
        project = self.root / "offline-demo"
        result = run(project)
        self.assertTrue(result["verified"])
        self.assertFalse(result["native_reviewed_delivery"])
        verified = verify_bundle(project / "calculation", project / "qt-config.json")
        self.assertEqual(result["bundle_sha256"], verified["bundle_sha256"])
        self.assertEqual(load(project / "demo-result.json"), result)
        before = {str(path.relative_to(project)): sha(path) for path in project.rglob("*") if path.is_file()}
        with self.assertRaisesRegex(QTError, "preserved"):
            run(project)
        self.assertEqual(before, {str(path.relative_to(project)): sha(path) for path in project.rglob("*") if path.is_file()})

    def test_exact_cash_lots_and_costs(self):
        result = simulate(self.config, self.bars)
        buy, sell = result["ledger"][:2]
        self.assertEqual((buy["month"], buy["symbol"], buy["quantity"], buy["cash_after"]), ("2023-04", "ALFA", 830, "20.07"))
        self.assertEqual((sell["side"], sell["sell_tax"], sell["cash_after"]), ("SELL", "9.95", "9950.21"))
        cash = Decimal("10000")
        holdings = {"ALFA": 0, "BETA": 0}
        for row in result["equity_curve"]:
            for trade in result["ledger"]:
                if trade["month"] != row["month"]:
                    continue
                self.assertLess(trade["signal_month"], row["month"])
                self.assertEqual(trade["quantity"] % 10, 0)
                side = 1 if trade["side"] == "BUY" else -1
                self.assertEqual(cash, Decimal(trade["cash_before"]))
                cash -= side * Decimal(trade["notional"]) + Decimal(trade["commission"]) + Decimal(trade["sell_tax"])
                holdings[trade["symbol"]] += side * trade["quantity"]
                self.assertGreaterEqual(cash, 0)
            self.assertEqual(row["holdings"], holdings)
            self.assertEqual(Decimal(row["wealth"]), cash + sum(q * self.bars[row["month"]][s]["close"] for s, q in holdings.items()))
        self.assertEqual(result["metrics"]["oos"]["months"], 6)
        self.assertEqual(Decimal(result["metrics"]["oos"]["initial_wealth"]), Decimal(result["equity_curve"][11]["wealth"]))

    def test_affordable_lot_before_volume_check(self):
        self.config["strategy"]["initial_cash"] = "9960.00"
        self.bars["2023-04"]["ALFA"]["volume"] = 820
        self.assertEqual(simulate(self.config, self.bars)["ledger"][0]["quantity"], 820)
        self.bars["2023-04"]["ALFA"]["volume"] = 819
        with self.assertRaisesRegex(QTError, "volume"):
            simulate(self.config, self.bars)

    def test_information_cutoff_and_no_future_close(self):
        baseline = simulate(self.config, self.bars)
        self.bars["2023-04"]["ALFA"]["close"] = Decimal("1")
        self.assertEqual(simulate(self.config, self.bars)["ledger"][0], baseline["ledger"][0])
        self.bars["2023-03"]["BETA"]["available_at"] = "2023-04-01T09:30:00+00:00"
        self.assertIn("skipped", simulate(self.config, self.bars)["signals"][0])
        self.config["strategy"]["execution_lag_months"] = 0
        with self.assertRaises(QTError):
            validate(self.config)

    def test_grid_and_exact_reproduction_including_report(self):
        one = self.root / "one"
        two = self.root / "two"
        self.assertEqual(produce(self.source, one)["files"], produce(self.source, two)["files"])
        verified = verify_bundle(one, self.source)
        self.assertEqual(len(verified["trials"]), 11)
        robustness = load(one / "robustness.json")
        for trial in verified["trials"]:
            outcome = robustness["outcomes"][trial["trial_id"]]
            self.assertEqual(digest(outcome), trial["repeat_sha256"])
            if trial["kind"] == "delay":
                self.assertGreater(outcome["ledger"][0]["month"], "2023-04")
        self.assertEqual(sha(self.data), self.config["data"]["sha256"])
        (one / "research-report.md").write_text("unverified", encoding="utf-8")
        bundle = load(one / "bundle.json")
        bundle["files"]["research-report.md"] = sha(one / "research-report.md")
        bundle["bundle_sha256"] = digest(bundle["files"])
        atomic(one / "bundle.json", bundle)
        with self.assertRaisesRegex(QTError, "report differs"):
            verify_bundle(one, self.source)

    def test_no_overwrite_and_invalid_history(self):
        with self.assertRaises(QTError):
            create(self.root)
        bad = self.root / "malformed.csv"
        bad.write_bytes(self.data.read_bytes().replace(b"2023-02,ALFA", b"2023-01,ALFA"))
        with self.assertRaisesRegex(QTError, "raw input"):
            research(self.config, bad)
        self.config["data"]["sha256"] = sha(bad)
        with self.assertRaisesRegex(QTError, "unique and ordered"):
            research(self.config, bad)
        self.config["split"]["train_end"] = "2024-01"
        with self.assertRaisesRegex(QTError, "contiguous"):
            validate(self.config)
