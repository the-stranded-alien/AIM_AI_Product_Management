"""The whole pack on one page: every criterion against its result, and whether your recommendation agrees."""
import argparse
from pathlib import Path
import re

from .common import PACK, PackError, finish, of, read_csv, read_json, read_text, run, table
from .cost import compare, load_sheet
from .evalset import case_problems, load_cases
from .risk import action_problems

STAGE_2 = {"drafts_passed": 90, "drafts_used_percent": 60, "switch_off_minutes": 15}


def evidence(results_file=None):
    sheet = load_sheet()
    model = compare(sheet)[sheet["chosen"]]
    inside = read_json(results_file or PACK / "stage-2-results.json")
    for key in (*STAGE_2, "drafts_read", "zero_rule_broken"):
        if key not in inside:
            raise PackError(f"the results of stage 2 have no “{key}”")
    passed = inside["drafts_passed"] / inside["drafts_read"] * 100
    return [
        ("No zero rule is broken", "broken" if model["broken"] or inside["zero_rule_broken"] else "none broken", not model["broken"] and not inside["zero_rule_broken"]),
        ("At least 27 of 30 cases pass", of(model["passed"], model["cases"]), model["go"]),
        ("At least 90 of 100 drafts pass inside the company", f"{inside['drafts_passed']} of {inside['drafts_read']}", passed >= STAGE_2["drafts_passed"]),
        ("People use at least 60% of the drafts", f"{inside['drafts_used_percent']}%", inside["drafts_used_percent"] >= STAGE_2["drafts_used_percent"]),
        ("Switched off in at most 15 minutes", f"{inside['switch_off_minutes']} minutes", inside["switch_off_minutes"] <= STAGE_2["switch_off_minutes"]),
    ], model


def says_go(path):
    """What the first sentence of a recommendation says: True for go, False for no-go."""
    text = read_text(path)
    first = re.search(r"we recommend[^.\n]*", text, re.I)
    if not first:
        raise PackError(f"{path.name}: begin with “We recommend”")
    if "[" in first[0]:
        raise PackError(f"{path.name}: the first sentence still has a [blank] to fill in")
    return not re.search(r"\bnot\b|\bno-go\b", first[0], re.I)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, help="another file with results of stage 2")
    parser.add_argument("--recommendation", type=Path, help="another recommendation")
    args = parser.parse_args()
    results = args.results.resolve() if args.results else None
    path = args.recommendation.resolve() if args.recommendation else PACK / "recommendation.md"
    rows, model = evidence(results)
    print("Launch pack: criteria and results\n")
    table(["Criterion", "Result", "Met?"], [[a, b, "yes" if ok else "NO"] for a, b, ok in rows])
    print(f"\n  Model: {model['name']}. Completed task: {model['completed']:.3f} dollars, with an assumed cost for each failure")
    go = all(ok for *_, ok in rows)
    print(f"  The evidence says: {'GO to 5% of the tickets' if go else 'NOT YET'}")
    problems = []
    if case_problems(load_cases()):
        problems.append("gate 1: a case has no expected behaviour or no reason")
    actions = read_csv(PACK / "actions.csv", ("action", "level", "undo", "risk"))
    problems += [f"gate 2: {p}" for p in action_problems(actions) if "undone" in p]
    if says_go(path) != go:
        problems.append(f"gate 3: {path.name} says {'go' if says_go(path) else 'no-go'}, and your own criteria say the opposite")
    return finish(problems, "The three gates of the capstone are met. Score the rest with the table in COURSE.md.")


if __name__ == "__main__":
    run(main)
