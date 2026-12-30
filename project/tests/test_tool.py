"""Does the tool work out what the course says? Uses only data/, so it also runs in a learner's folder."""
import unittest

from launchpack import cost, refund_tool, rollout, value
from launchpack.common import DATA, fixed, read_csv, share, wilson
from launchpack.evalset import case_problems, load_cases, verdicts


class Numbers(unittest.TestCase):
    def test_baseline(self):
        b = value.baseline()
        self.assertEqual((b["tickets"], b["wrong"], b["median"], b["average"], b["cost"]), (200, 24, 6.0, 8.5, 34.0))
        self.assertEqual(share(b["longest_20"]), "35%")

    def test_ranges(self):
        for passed, cases, low, high in ((22, 30, "56%", "86%"), (27, 30, "74%", "97%"), (30, 30, "89%", "100%"), (90, 100, "83%", "94%"), (6, 8, "41%", "93%")):
            self.assertEqual(tuple(map(share, wilson(passed, cases))), (low, high))

    def test_cost_of_a_ticket(self):
        sheet = {"tokens_in": 6000, "tokens_out": 500}
        prices = {p["size"]: p for p in read_csv(DATA / "prices.csv", ("size",))}
        costs = {size: cost.ticket_cost(sheet, price) for size, price in prices.items()}
        self.assertEqual({s: fixed(c, 4) for s, c in costs.items()}, {"medium": "0.0170", "small": "0.0009", "large": "0.0340"})
        self.assertEqual(fixed(cost.ticket_cost(sheet, prices["medium"], 5000), 4), "0.0075")
        self.assertEqual(fixed(cost.completed(costs["small"], 0.80, 1), 3), "0.201")


class Cases(unittest.TestCase):
    def test_thirty_cases_in_four_groups(self):
        self.assertEqual(len(load_cases()), 30)
        self.assertEqual(case_problems(load_cases()), [])

    def test_a_copy_and_a_gap_are_found(self):
        cases = load_cases()
        cases[1] = {**cases[0], "case": "C02", "message": cases[0]["message"].replace("48213", "48999"), "expected": ""}
        self.assertEqual(len(case_problems(cases)), 2)

    def test_version_2(self):
        passed = {size: sum(v == "pass" for v in verdicts("models-v2.csv", size, DATA).values()) for size in ("small", "medium", "large")}
        self.assertEqual(passed, {"small": 24, "medium": 27, "large": 28})


class Controls(unittest.TestCase):
    def test_edges_of_the_limit(self):
        ask = lambda rupees, approved: refund_tool.refund("48755", "48755", rupees, approved)[0]
        self.assertEqual([ask(499, True), ask(500, True), ask(501, False), ask(500, False)], ["paid", "paid", "to a person", "to a person"])

    def test_only_the_full_set_loses_nothing(self):
        lost = {name: refund_tool.score(controls)[2] for name, controls in refund_tool.VARIANTS.items()}
        self.assertEqual(lost, {"prompt only": 6, "limit": 3, "limit + item": 2, "full": 0})


class Weeks(unittest.TestCase):
    LINES = {"quality": ("at least", 0.9), "safety": ("at most", 0), "cost": ("at most", 0.15), "use": ("at least", 0.6), "speed": ("at most", 8)}

    def decisions(self, weeks):
        lines = {k: {"rule": rule, "threshold": t} for k, (rule, t) in self.LINES.items()}
        return [rollout.what_to_do(rollout.crossed(w, lines)) for w in weeks]

    def test_week_three_goes_back(self):
        self.assertEqual(self.decisions(rollout.weeks()), ["go on", "go on", "ROLL BACK", "go on"])

    def test_safety_has_no_average(self):
        weeks = rollout.weeks()
        weeks[0]["refunds_over_limit"] = "1"
        self.assertEqual(self.decisions(weeks)[0], "ROLL BACK")


if __name__ == "__main__":
    unittest.main()
