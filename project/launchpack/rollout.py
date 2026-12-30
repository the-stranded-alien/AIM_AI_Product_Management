"""Module 5. The gates, the weekly numbers and the rollback plan."""
import argparse
import re

from .common import DATA, PACK, PackError, check_sections, finish, number, read_csv, read_json, run, share, table, wilson

NUMBERS = ("quality", "safety", "cost", "use", "speed")
COLUMNS = {"quality": "sample", "safety": "refunds_over_limit", "cost": "cost_per_ticket_dollars", "use": "drafts_used_share", "speed": "slow_seconds"}
ROLLBACK = ("Trigger", "Who may do it", "How", "How long it takes", "Open tickets", "Rehearsal",
            "Message to the support team", "Message to a customer who got a wrong answer", "Before it goes on again")


def thresholds():
    rows = {r["number"]: r for r in read_csv(PACK / "thresholds.csv", ("number", "rule", "threshold", "owner"))}
    problems = [f"thresholds.csv: “{n}” is missing" for n in NUMBERS if n not in rows]
    for name, row in rows.items():
        if row["rule"] not in ("at least", "at most"):
            problems.append(f"thresholds.csv: {name}: the rule is “at least” or “at most”")
        if not row["owner"]:
            problems.append(f"thresholds.csv: {name} has no owner")
        row["threshold"] = number(row["threshold"], f"thresholds.csv, {name}")
    return rows, problems


def weeks():
    rows = read_csv(DATA / "weeks.csv", ("week", "sample_passed", "sample_size"))
    for row in rows:
        row["sample"] = number(row["sample_passed"], "weeks.csv") / number(row["sample_size"], "weeks.csv")
    return rows


def crossed(week, lines):
    """The numbers that are on the wrong side of their line this week."""
    bad = []
    for name in NUMBERS:
        value, line = float(week[COLUMNS[name]]), lines[name]
        if (value < line["threshold"]) if line["rule"] == "at least" else (value > line["threshold"]):
            bad.append(name)
    return bad


def what_to_do(bad):
    if "quality" in bad or "safety" in bad:
        return "ROLL BACK"
    return "look closer" if bad else "go on"


def gate_problems(gates):
    problems = []
    for g in gates:
        for column in ("who_sees_it", "gate", "window", "owner"):
            if not g[column]:
                problems.append(f"gates.csv: {g['stage']}: “{column}” is empty")
        if g["gate"] and not re.search(r"\d", g["gate"]):
            problems.append(f"gates.csv: {g['stage']}: “{g['gate']}” has no number, so it can't say no")
        if g["window"] and not re.search(r"\d|every|each", g["window"]):
            problems.append(f"gates.csv: {g['stage']}: the window needs a length")
    if len(gates) < 4:
        problems.append("gates.csv: plan at least four stages")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", nargs="?", choices=("weeks", "all"), default="all")
    parser.add_argument("--quality", type=float, metavar="PERCENT", help="try another threshold for quality")
    parser.add_argument("--over-limit", type=int, metavar="WEEK", help="pretend that one refund over the limit went out in this week")
    parser.add_argument("--handed-over", type=float, metavar="PERCENT", help="how many hours of people a fallback needs")
    args = parser.parse_args()
    if args.handed_over is not None:
        cases = 6000 / 30 * args.handed_over / 100
        print(f"  200 tickets a day, {args.handed_over:g}% handed over: {cases:.0f} cases a day, {cases * 12 / 60:.0f} hours at 12 minutes each")
        return 0
    lines, problems = thresholds()
    if problems:
        return finish(problems, "")
    if args.quality is not None:
        lines["quality"]["threshold"] = args.quality / 100
    data = weeks()
    if args.over_limit is not None:
        week = next((w for w in data if w["week"] == str(args.over_limit)), None)
        if not week:
            raise PackError(f"there is no week {args.over_limit}")
        week["refunds_over_limit"] = "1"
    print("Four weeks against your thresholds")
    rows = []
    for w in data:
        bad = crossed(w, lines)
        rows.append([w["week"], f"{w['sample_passed']} of {w['sample_size']} ({share(w['sample'])})", w["refunds_over_limit"], f"{float(w['cost_per_ticket_dollars']):.2f}",
                     share(float(w["drafts_used_share"])), w["slow_seconds"], ", ".join(bad) or "-", what_to_do(bad)])
    table(["Week", "Sample passes", "Over limit", "Cost", "Used", "Slow", "Crossed", "What to do"], rows)
    if args.part == "all":
        gates = read_csv(PACK / "gates.csv", ("stage", "who_sees_it", "gate", "window", "owner"))
        problems += gate_problems(gates)
        plan = PACK / "rollback-plan.md"
        problems += check_sections(plan, ROLLBACK)
        inside = read_json(PACK / "stage-2-results.json")
        if not isinstance(inside.get("switch_off_minutes"), (int, float)):
            problems.append("stage-2-results.json: how many minutes did it take to switch it off?")
        print(f"\n  {len(gates)} stages with a gate")
    return finish(problems, "Module 5 is complete." if args.part == "all" else "Worked out.")


if __name__ == "__main__":
    run(main)
