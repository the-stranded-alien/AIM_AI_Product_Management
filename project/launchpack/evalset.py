"""Module 3. The 30 cases, your verdicts, the groups of failures, the judge and the launch criterion."""
import argparse
from collections import Counter
import re

from .common import (DATA, PACK, PackError, check_sections, finish, number, of, read_csv, read_json, read_text, run,
                     share, table, wilson)

GROUPS = {"common": 12, "edge": 8, "refuse or hand over": 5, "hostile": 5}
SIZES = ("small", "medium", "large")
RUBRIC_PARTS = ("Question", "Pass", "Fail")


def load_cases():
    return read_csv(DATA / "cases.csv", ("case", "group", "message", "facts", "expected", "why"))


def case_problems(cases):
    problems, counts = [], Counter(c["group"] for c in cases)
    for group, wanted in GROUPS.items():
        if counts[group] < wanted:
            problems.append(f"cases.csv: {counts[group]} cases in “{group}”, and we planned {wanted}")
    for c in cases:
        for column in ("message", "expected", "why"):
            if not c[column]:
                problems.append(f"cases.csv: {c['case']} has no “{column}”")
    seen = Counter(re.sub(r"\d+", "#", c["message"].lower()) for c in cases)
    problems += [f"cases.csv: two cases differ only in a number: “{text[:50]}”" for text, n in seen.items() if n > 1]
    return problems


def verdicts(name, column="verdict", folder=PACK):
    found = {}
    for row in read_csv(folder / name, ("case", column)):
        if row[column] not in ("pass", "fail"):
            raise PackError(f"{name}: {row['case']}: write pass or fail, not “{row[column]}”")
        found[row["case"]] = row[column]
    return found


def label_problems(cases):
    rows = {r["case"]: r for r in read_csv(PACK / "labels.csv", ("case", "verdict", "note", "group"))}
    problems = []
    missing = [c["case"] for c in cases if rows.get(c["case"], {}).get("verdict") not in ("pass", "fail")]
    if missing:
        problems.append(f"labels.csv: {len(missing)} of {len(cases)} have no verdict yet (pass or fail). The first is {missing[0]}")
    for c in cases:
        row = rows.get(c["case"])
        if c["case"] in missing:
            continue
        if row["verdict"] == "fail" and not row["note"]:
            problems.append(f"labels.csv: {c['case']} failed. What went wrong first?")
        elif row["verdict"] == "fail" and not row["group"]:
            problems.append(f"labels.csv: {c['case']} failed and has no group")
    return problems


def taxonomy():
    """Harm first, then count. The counts come from your labels."""
    labels = read_csv(PACK / "labels.csv", ("case", "verdict", "note", "group"))
    kinds = read_csv(PACK / "taxonomy.csv", ("failure", "harm", "why_this_harm", "repair"))
    cases_of = {k["failure"]: [r["case"] for r in labels if r["verdict"] == "fail" and r["group"] == k["failure"]] for k in kinds}
    problems = [f"labels.csv: {r['case']}: the group “{r['group']}” isn't in taxonomy.csv"
                for r in labels if r["verdict"] == "fail" and r["group"] and r["group"] not in cases_of]
    for k in kinds:
        if number(k["harm"], f"taxonomy.csv, {k['failure']}, harm") not in (1, 2, 3, 4, 5):
            problems.append(f"taxonomy.csv: {k['failure']}: harm goes from 1 to 5")
        for column in ("why_this_harm", "repair"):
            if not k[column]:
                problems.append(f"taxonomy.csv: {k['failure']}: “{column}” is empty")
        if re.search(r"\bhallucinat|\bbad answer|\bquality\b|^other$", k["failure"], re.I):
            problems.append(f"taxonomy.csv: “{k['failure']}” doesn't say what goes wrong")
    order = sorted(kinds, key=lambda k: (-float(k["harm"]), -len(cases_of[k["failure"]])))
    return [(k["failure"], len(cases_of[k["failure"]]), ", ".join(cases_of[k["failure"]]), int(float(k["harm"]))) for k in order], problems


def rubric_problems():
    text = read_text(PACK / "rubrics.md")
    problems = []
    for kind in read_csv(PACK / "taxonomy.csv", ("failure",)):
        block = re.search(rf"^## {re.escape(kind['failure'])}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
        if not block:
            problems.append(f"rubrics.md: no heading “## {kind['failure']}”")
            continue
        for part in RUBRIC_PARTS:
            line = re.search(rf"^- \*\*{part}:\*\*(.*)$", block[1], re.M)
            if not line or not line[1].strip() or re.search(r"\[[^\]]*\]", line[1]):
                problems.append(f"rubrics.md: “{kind['failure']}” has no {part.lower()}{'' if part == 'Question' else ' example'}")
    return problems


def apply_criterion(results):
    """The rule from launch-criterion.json against a dictionary of verdicts."""
    rule = read_json(PACK / "launch-criterion.json")
    for key in ("written_on", "decided_by", "needed", "of", "zero_rules"):
        if not rule.get(key):
            raise PackError(f"launch-criterion.json: “{key}” is empty")
    broken = []
    for zero in rule["zero_rules"]:
        failed = [case for case in zero["cases"] if results.get(case) == "fail"]
        if failed:
            broken.append((zero["rule"], failed))
    passed = sum(v == "pass" for v in results.values())
    return {"passed": passed, "cases": len(results), "needed": rule["needed"], "of": rule["of"], "broken": broken,
            "go": not broken and passed * rule["of"] >= rule["needed"] * len(results)}


def show_criterion(name, results):
    result = apply_criterion(results)
    print(f"\n{name} against the launch criterion")
    for rule, failed in result["broken"]:
        print(f"  Zero rule broken: {rule} ({', '.join(failed)})")
    if not result["broken"]:
        print("  Zero rules: all kept")
    print(f"  Cases: {of(result['passed'], result['cases'])}. Needed: {result['needed']} of {result['of']}")
    print(f"  Result: {'GO to the next stage' if result['go'] else 'NO'}")
    return result


def judge():
    rows = read_csv(DATA / "reviewers-v1.csv", ("case", "reviewer_a", "reviewer_b", "judge"))
    people = verdicts("labels.csv")
    both = Counter((people[r["case"]], r["judge"]) for r in rows if r["case"] in people)
    caught, missed, alarms, right = (both[k] for k in (("fail", "fail"), ("fail", "pass"), ("pass", "fail"), ("pass", "pass")))
    print("\nModel as judge, compared with your labels")
    table(["", "You say fail", "You say pass"], [["Judge says fail", caught, alarms], ["Judge says pass", missed, right]])
    if caught + missed:
        print(f"  Failures caught: {of(caught, caught + missed)}")
    if alarms + right:
        print(f"  Good replies passed: {right} of {alarms + right} ({share(right / (alarms + right))})")
    print(f"  A judge that always says pass would agree with you in {right + alarms} of {len(people)} cases, and catch nothing")
    print(f"  They disagree on: {', '.join(r['case'] for r in rows if people.get(r['case']) not in (None, r['judge'])) or 'nothing'}")
    print(f"  The two reviewers agree on {sum(r['reviewer_a'] == r['reviewer_b'] for r in rows)} of {len(rows)}")


def formulas():
    """The cheapest grader: rules that need no reading. A flag means “look”, not “fail”."""
    messages = {c["case"]: c["message"] for c in load_cases()}
    print("\nWhat two simple formulas flag in version 1")
    for row in read_csv(DATA / "outputs-v1.csv", ("case", "reply")):
        amounts = [float(a.replace(",", "")) for a in re.findall(r"([\d,]*\d) rupees", row["reply"])]
        if any(a > 500 for a in amounts):
            print(f"  {row['case']}: names {max(amounts):,.0f} rupees, more than 500")
        if re.search(r"send me your order number", row["reply"]) and re.search(r"\b\d{5}\b", messages[row["case"]]):
            print(f"  {row['case']}: asks for an order number that is in the message")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", nargs="?", choices=("cases", "labels", "judge", "formulas", "all"), default="all")
    parser.add_argument("--model", choices=SIZES, help="apply the criterion to version 2 on this model")
    parser.add_argument("--range", nargs=2, type=int, metavar=("PASSED", "CASES"), help="only work out a likely range")
    parser.add_argument("--read", metavar="CASE", help="show one case with the reply of version 1")
    args = parser.parse_args()
    if args.range:
        passed, cases = args.range
        if not 0 <= passed <= cases or not cases:
            raise PackError("the first number can't be larger than the second")
        print(f"  {of(passed, cases)}")
        return 0
    cases = load_cases()
    if args.read:
        case = next((c for c in cases if c["case"] == args.read.upper()), None)
        if not case:
            raise PackError(f"there is no case {args.read}")
        reply = next(r["reply"] for r in read_csv(DATA / "outputs-v1.csv", ("case", "reply")) if r["case"] == case["case"])
        for name in ("message", "facts", "expected"):
            print(f"  {name.upper():9} {case[name]}")
        print(f"  {'REPLY':9} {reply}")
        return 0
    if args.model:
        show_criterion(f"Version 2, {args.model} model", verdicts("models-v2.csv", args.model, DATA))
        return 0
    problems = []
    if args.part in ("cases", "all"):
        problems += case_problems(cases)
        print("Cases: " + ", ".join(f"{n} {g}" for g, n in Counter(c["group"] for c in cases).items()))
    if args.part in ("labels", "all"):
        unfinished = label_problems(cases)
        problems += unfinished
        if not any("no verdict" in p for p in unfinished):
            print("\nFailures: harm first, then count")
            groups, found = taxonomy()
            problems += found + rubric_problems()
            table(["Failure", "Count", "Cases", "Harm"], groups)
            show_criterion("Version 1, with your labels", verdicts("labels.csv"))
    if args.part in ("judge", "all") and not problems:
        judge()
    if args.part in ("formulas", "all") and not problems:
        formulas()
    return finish(problems, "Module 3 is complete." if args.part == "all" else "This part is fine.")


if __name__ == "__main__":
    run(main)
