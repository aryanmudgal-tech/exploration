from collections import Counter
from datetime import date
import unittest

from compare import lots, notices, read, section_check, terms, weather


class Checks(unittest.TestCase):
    def test_distinct_terms_and_synonym(self):
        self.assertEqual(terms("saline and Sodium\nChloride"), {"sodium chloride"})
        self.assertEqual(section_check(terms("lidocaine"), terms("saline")), "review")
        self.assertEqual(section_check(terms("lidocaine"), terms("affected product")), "abstain")

    def test_snapshot_terms(self):
        self.assertEqual(Counter(notices().values()), {"same terms": 5, "abstain": 1, "review": 1})

    def test_matching_with_context(self):
        rows = read("recall-99613.csv")
        self.assertEqual(lots(rows, date(2026, 7, 23)),
                         {"shared": 16, "bulletin only": 0, "database only": 3,
                          "of those, dated before initiation": 3})
        self.assertEqual(lots(rows, date(2026, 4, 1))["of those, dated before initiation"], 0)
        with self.assertRaises(ValueError):
            lots(rows + rows[:1], date(2026, 7, 23))

    def test_do_not_match_lot_alone(self):
        rows = read("recall-99613.csv")
        rows[0]["device_id"] = "different-model"
        output = lots(rows, date(2026, 7, 23))
        self.assertEqual((output["shared"], output["bulletin only"]), (15, 1))

    def test_validation_sample_links(self):
        cases = read("validation-set.csv")
        self.assertEqual([row["case"] for row in cases], [str(i) for i in range(1, 31)])
        for key in ["event_id", "bulletin_url", "one_recall_number"]:
            self.assertEqual(len({r[key] for r in cases}), 30)
        for row in cases:
            self.assertRegex(row["event_id"], r"^\d{5,6}$")
            self.assertRegex(row["one_recall_number"], r"^Z-\d{4}-\d{4}$")
            self.assertTrue(row["bulletin_url"].startswith("https://www.fda.gov/"))
            self.assertTrue(row["corroborating_fda_url"].startswith("https://www.accessdata.fda.gov/"))
            if "event_id=" in row["first_cdrh_link"]:
                self.assertIn("event_id=" + row["event_id"] + "&", row["first_cdrh_link"])
            else:
                self.assertIn("?id=223856", row["first_cdrh_link"])
                self.assertEqual(row["event_id"], "100262")

    def test_weather_fields(self):
        rows = read("weather.csv")
        self.assertEqual(weather(rows), (8, {"equal": 40}))
        rows[0]["wind_mph"] = "999"
        rows[1]["pressure_mb"] = ""
        self.assertEqual(weather(rows), (8, {"equal": 38, "review": 1, "missing": 1}))

    def test_weather_pairing(self):
        rows = read("weather.csv")
        with self.assertRaises(ValueError):
            weather(rows[1:])
        with self.assertRaises(ValueError):
            weather(rows + rows[:1])


if __name__ == "__main__":
    unittest.main()
