import unittest
from reproduce import experiment, rows, score


class ExperimentTests(unittest.TestCase):
    def setUp(self):
        self.records = experiment()["results"]

    def test_expected_labels(self):
        self.assertEqual([r["id"] for r in self.records], list("ABCDEFGHIJ"))
        for record in self.records:
            self.assertEqual(record["decision"], record["expected"])

    def test_matched_pair(self):
        a, b = self.records[:2]
        self.assertEqual(a["score"], b["score"])
        self.assertNotEqual(a["contextual"], b["contextual"])
        self.assertEqual(a["missing"], ["disposition", "investigation"])

    def test_no_label_input_to_score(self):
        training = rows("flow-training.csv")
        for expected in ("HUMAN_REVIEW", "REQUEST_EVIDENCE"):
            self.assertEqual(score(dict(burst="1", unusual_peer="1", expected=expected),
                                   training), 0.9)

    def test_low_score_does_not_suppress_evidence(self):
        self.assertEqual(self.records[8]["score"], 0.1)
        self.assertTrue(self.records[8]["contextual"])

    def test_bad_feature(self):
        with self.assertRaises(ValueError):
            score(dict(burst="unknown", unusual_peer="1"), rows("flow-training.csv"))

    def test_instrument_coverage(self):
        provisions = [r["provision"].split("(")[0] for r in rows("review-prompts.csv")]
        self.assertEqual(provisions, [r["provision"] for r in rows("regulations.csv")])
        for row in rows("review-prompts.csv"):
            self.assertEqual(len(row), 4)
            self.assertTrue(all(row.values()))
