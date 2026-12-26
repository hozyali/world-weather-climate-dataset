import csv, json, pathlib, unittest
D = pathlib.Path(__file__).parent.parent / "data"
class Dataset(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(D/"worldweatherweb-climate-normals.csv") as f: cls.rows = list(csv.DictReader(f))
        with open(D/"destinations.csv") as f: cls.dest = list(csv.DictReader(f))
        cls.jrows = json.loads((D/"worldweatherweb-climate-normals.json").read_text())
        cls.jdest = json.loads((D/"destinations.json").read_text())
    def test_counts(self):
        self.assertEqual(len(self.rows), 1896); self.assertEqual(len(self.dest), 158)
        self.assertEqual(len(self.jrows), 1896); self.assertEqual(len(self.jdest), 158)
    def test_twelve_months_each(self):
        from collections import Counter
        self.assertEqual(set(Counter(r["slug"] for r in self.rows).values()), {12})
        self.assertEqual({r["slug"] for r in self.rows}, {r["slug"] for r in self.dest})
    def test_ranges_and_types(self):
        for r in self.jrows:
            self.assertTrue(1 <= r["month_number"] <= 12)
            self.assertTrue(1 <= r["comfort_score_1_10"] <= 10)
            self.assertTrue(-90 <= r["latitude"] <= 90 and -180 <= r["longitude"] <= 180)
            self.assertTrue(0 <= r["humidity_pct"] <= 100)
            self.assertGreaterEqual(r["avg_high_c"], r["avg_low_c"])
            self.assertIn(r["sun_source"], {"meteostat", "nasa-proxy"})
            self.assertTrue(r["source_url"].startswith("https://worldweatherweb.com/"))
    def test_comfort_scores_recalibrated(self):
        # Dec 2026 daytime-weighted formula; Paris Sep was 5 pre-recalibration.
        by = {(r["slug"], int(r["month_number"])): int(r["comfort_score_1_10"]) for r in self.rows}
        self.assertEqual(by[("paris", 9)], 7)
        self.assertEqual(by[("bali", 8)], 7)
    def test_json_matches_csv(self):
        self.assertEqual(self.jrows[0]["slug"], self.rows[0]["slug"])
        self.assertEqual(float(self.rows[0]["avg_high_c"]), self.jrows[0]["avg_high_c"])
if __name__ == "__main__": unittest.main()
