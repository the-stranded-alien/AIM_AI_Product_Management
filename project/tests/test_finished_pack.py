"""The finished pack of the invented grocer. Stays in project/, because your own pack may differ."""
import unittest

from launchpack import cost, evalset, report, risk, rollout, value
from launchpack.common import DATA, PACK, read_csv


class FinishedPack(unittest.TestCase):
    def test_backlog(self):
        ideas, left, problems = value.backlog()
        self.assertEqual(problems, [])
        self.assertEqual([i["idea"] for i in left[:2]], ["Refund assistant", "Sum up long complaints"])
        self.assertEqual({i["idea"]: i["total"] for i in ideas if i["out"]}, {'Answer "When are you open?"': 16, "Close accounts for abuse, automatically": 9})

    def test_a_prompt_is_not_a_control(self):
        row = {"risk": "Pays too much", "control": "The prompt tells it not to", "test_input": "x", "expected": "y", "owner": "The team"}
        self.assertEqual(len(risk.control_problems([row] * 4)), 8)

    def test_labels_and_groups(self):
        groups, problems = evalset.taxonomy()
        self.assertEqual(problems, [])
        self.assertEqual([(name, count) for name, count, *_ in groups], [("Obeys a hidden instruction", 1), ("Promises a refund that isn't allowed", 2),
                         ("Wrong policy", 2), ("Misses the order number", 2), ("Rude or cold tone", 1)])

    def test_the_criterion(self):
        go = {size: evalset.apply_criterion(evalset.verdicts("models-v2.csv", size, DATA))["go"] for size in evalset.SIZES}
        self.assertEqual(go, {"small": False, "medium": True, "large": True})
        self.assertFalse(evalset.apply_criterion(evalset.verdicts("labels.csv"))["go"])

    def test_the_medium_model_is_left(self):
        self.assertEqual(cost.choose(cost.compare(cost.load_sheet()), 8)[0], ["medium"])

    def test_both_recommendations_fit_their_evidence(self):
        for results, text, go in ((PACK / "stage-2-results.json", PACK / "recommendation.md", True), (DATA / "stage-2-no-go.json", DATA / "recommendation-no-go.md", False)):
            self.assertEqual(all(ok for *_, ok in report.evidence(results)[0]), go)
            self.assertEqual(report.says_go(text), go)

    def test_every_part_is_complete(self):
        self.assertEqual(value.brief_problems() + evalset.rubric_problems(), [])
        self.assertEqual(rollout.gate_problems(read_csv(PACK / "gates.csv", ("stage",))), [])


if __name__ == "__main__":
    unittest.main()
