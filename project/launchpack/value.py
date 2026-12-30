"""Module 1. Today's numbers, the scored backlog and the feature brief."""
import argparse
import re
from statistics import mean, median

from .common import DATA, PACK, check_sections, finish, number, read_csv, run, sections, share, table, wilson

COST_OF_A_MINUTE = 4  # rupees, invented
SCORES = ("value", "feasibility", "cost_of_a_mistake", "ease_of_checking")
BRIEF = ("Problem", "User", "Value hypothesis", "Baseline", "What it does", "What it doesn't do",
         "Risks", "Evidence needed before the first customer", "Owner")


def baseline():
    tickets = read_csv(DATA / "tickets.csv", ("minutes", "reply_right"))
    minutes = [number(t["minutes"], "tickets.csv") for t in tickets]
    wrong = sum(t["reply_right"] == "no" for t in tickets)
    return {"tickets": len(tickets), "median": median(minutes), "average": mean(minutes), "wrong": wrong,
            "cost": mean(minutes) * COST_OF_A_MINUTE,
            "longest_20": sum(sorted(minutes)[-20:]) / sum(minutes), "range": wilson(wrong, len(tickets))}


def backlog(rows=None):
    """Knock out first, score second. Returns the ideas with a total and a rank or “out”."""
    rows = rows or read_csv(PACK / "backlog.csv", ("idea", "rule_or_search", "one_mistake_unbearable", *SCORES, "why"))
    ideas, problems = [], []
    for row in rows:
        points = [number(row[s], f"backlog.csv, {row['idea']}, {s}") for s in SCORES]
        if any(p not in (1, 2, 3, 4, 5) for p in points):
            problems.append(f"backlog.csv: {row['idea']}: scores go from 1 to 5")
        for column in ("rule_or_search", "one_mistake_unbearable"):
            if row[column] not in ("yes", "no"):
                problems.append(f"backlog.csv: {row['idea']}: answer “{column}” with yes or no")
        if not row["why"]:
            problems.append(f"backlog.csv: {row['idea']}: write down where the scores come from")
        out = "yes" in (row["rule_or_search"], row["one_mistake_unbearable"])
        ideas.append({"idea": row["idea"], "total": int(sum(points)), "out": out, "row": row})
    left = sorted((i for i in ideas if not i["out"]), key=lambda i: -i["total"])
    for idea in ideas:
        idea["rank"] = "out" if idea["out"] else 1 + sum(other["total"] > idea["total"] for other in left)
    if len(ideas) < 3:
        problems.append("backlog.csv: score at least three ideas")
    if not left:
        problems.append("backlog.csv: every idea is out")
    return ideas, left, problems


def hangs_on(left):
    """Which score of the winner, lowered alone, would cost it the first place?"""
    if len(left) < 2:
        return []
    first, second = left[0], left[1]
    lines = []
    for score in SCORES:
        have = int(float(first["row"][score]))
        need = have - (first["total"] - second["total"]) - 1
        if need >= 1:
            lines.append(f"{score.replace('_', ' ')} at {need} instead of {have}: “{second['idea']}” takes first place")
    return lines


def brief_problems():
    path = PACK / "feature-brief.md"
    problems = check_sections(path, BRIEF)
    hypothesis = sections(path).get("value hypothesis", "")
    if hypothesis.strip():
        if len(re.findall(r"\d+", hypothesis)) < 4:
            problems.append("feature-brief.md: the hypothesis needs a number for today and a target")
        if not re.search(r"\b20\d\d\b", hypothesis):
            problems.append("feature-brief.md: the hypothesis has no date")
        if not re.search(r"\bstop\b", hypothesis, re.I):
            problems.append("feature-brief.md: the hypothesis doesn't say what would make you stop")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("part", nargs="?", choices=("baseline", "backlog", "brief", "all"), default="all")
    part, problems = parser.parse_args().part, []
    if part in ("baseline", "all"):
        b = baseline()
        print("Baseline: how the work goes today")
        table(["Number", "Result"], [
            ["Tickets in the sample", b["tickets"]], ["Median handling time", f"{b['median']:.1f} minutes"],
            ["Average handling time", f"{b['average']:.1f} minutes"],
            ["Wrong replies", f"{b['wrong']} of {b['tickets']}, {share(b['wrong'] / b['tickets'])} "
                              f"(likely range {share(b['range'][0])} to {share(b['range'][1])})"],
            ["Cost of one ticket", f"{b['cost']:.0f} rupees"],
            ["Time for the longest 20 tickets", share(b["longest_20"]) + " of all time"]])
    if part in ("backlog", "all"):
        ideas, left, found = backlog()
        problems += found
        print("\nBacklog: knock out first, score second")
        table(["Idea", "Total", "Rank"], [[i["idea"], i["total"], i["rank"]] for i in sorted(ideas, key=lambda i: -i["total"])])
        for line in hangs_on(left):
            print(f"  The decision hangs on {line}")
    if part in ("brief", "all"):
        problems += brief_problems()
    return finish(problems, {"baseline": "The baseline is measured.", "backlog": "The backlog has an order you can defend.",
                             "brief": "The brief is complete.", "all": "Module 1 is complete."}[part])


if __name__ == "__main__":
    run(main)
