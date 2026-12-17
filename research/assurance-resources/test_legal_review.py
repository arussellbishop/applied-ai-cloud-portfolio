import unittest
from check import rows
from legal_review import assess


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.cases = {c["id"]: c for c in rows("cases.csv")}
        self.case = self.cases["04"]

    def review(self, day="2026-08-01", micro="no", tier="2", **changes):
        return assess(dict(self.case, **changes), day, micro, tier)

    def test_dates(self):
        for day, expected in [("bad", "CHECK_DATE"), ("2022-09-30", "CHECK_LAW_VERSION"),
                              ("2026-12-18", "CHECK_LAW_VERSION")]:
            self.assertEqual(self.review(day)[0], expected)
        for day in ("2022-10-01", "2026-07-13"):
            self.assertEqual(self.review(day)[1], "CHECK_EARLIER_CODE")
        self.assertEqual(self.review("2026-07-14")[1], "CHECK_MEASURE_DATES")

    def test_exemption(self):
        self.assertEqual(self.review(micro="unknown")[0], "CHECK_REG16")
        self.assertEqual(self.review(micro="yes")[0], "REVIEW_REG16_EXEMPTION")

    def test_tier(self):
        self.assertEqual(self.review(tier="3"), ("HUMAN_REVIEW", "VOLUNTARY_CODE"))
        self.assertEqual(self.review(tier="?")[1], "CHECK_TIER")

    def test_scope(self):
        self.assertEqual(self.review(clause="6(1)")[0], "CHECK_SCOPE")
        self.assertEqual(self.review(scope_confirmed="no")[0], "CHECK_SCOPE")
        self.assertEqual(self.review(clause="7")[0], "UNMAPPED")

    def test_quality(self):
        for quality, label in [("conflict", "ESCALATE"), ("stale", "REFRESH"),
                               ("unknown", "ABSTAIN")]:
            self.assertEqual(self.review(quality=quality)[0], label)

    def test_missing_fields(self):
        for rule in rows("evidence.csv"):
            fields = rule["required_fields"].split("|")
            for field in fields:
                remaining = "|".join(f for f in fields if f != field)
                self.assertEqual(self.review(provider="network", clause=rule["clause"],
                                             present=remaining)[0], "REQUEST_EVIDENCE")

    def test_record_links(self):
        links = rows("crosswalk.csv")
        self.assertEqual(len(links), 10)
        self.assertEqual({r["clause"] for r in links},
                         {r["clause"] for r in rows("evidence.csv")})
        self.assertEqual(len(rows("regulations.csv")), 17)
        for row in rows("review-record.csv"):
            case = self.cases[row["evidence_ids"]]
            self.assertEqual(case["clause"], row["clause"])
            self.assertEqual(assess(case, row["event_date"], row["micro_status"],
                                    row["tier"])[0], row["decision"])


if __name__ == "__main__":
    unittest.main()
