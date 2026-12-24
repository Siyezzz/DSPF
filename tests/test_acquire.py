import io
import sys
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from acquire import normalize


class AcquisitionTests(unittest.TestCase):
    def archive(self, text):
        target = io.BytesIO()
        with zipfile.ZipFile(target, "w") as archive:
            archive.writestr("source.csv", text)
        return target.getvalue()

    def test_extracts_only_monthly_value_weighted_table(self):
        text = "Provider metadata\nAverage Value Weighted Returns -- Monthly\n,SMALL LoBM,ME1 BM2,SMALL HiBM,BIG LoBM,ME2 BM2,BIG HiBM\n202609, 1, 2, 3, 4, 5, 6\n202610, 2, 3, 4, 5, 6, 7\n\nAverage Equal Weighted Returns -- Monthly\n202609,99,99,99,99,99,99\n"
        result, latest = normalize(self.archive(text))
        self.assertEqual(latest, "2026-10")
        self.assertEqual(result.splitlines()[1:], ["2026-09,1,2,3,4,5,6", "2026-10,2,3,4,5,6,7"])

    def test_provider_contract_change_fails_explicitly(self):
        text = "Average Value Weighted Returns -- Monthly\n,unexpected\n202610,2\n"
        with self.assertRaisesRegex(ValueError, "column contract"):
            normalize(self.archive(text))

    def test_rejects_malformed_duplicate_and_reversed_months(self):
        header = "Average Value Weighted Returns -- Monthly\n,SMALL LoBM,ME1 BM2,SMALL HiBM,BIG LoBM,ME2 BM2,BIG HiBM\n"
        for month in ("2026XX", "202613", "202609", "202608"):
            with self.subTest(month=month):
                text = header + "202609,1,2,3,4,5,6\n" + month + ",2,3,4,5,6,7\n\n"
                with self.assertRaises(ValueError):
                    normalize(self.archive(text))

    def test_rejects_empty_monthly_section(self):
        with self.assertRaisesRegex(ValueError, "column contract"):
            normalize(self.archive("Average Value Weighted Returns -- Monthly\n"))


if __name__ == "__main__":
    unittest.main()
