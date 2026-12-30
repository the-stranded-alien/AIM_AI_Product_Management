"""Module 2. The map of actions, and one control and test for each risk."""
import re

from .common import PACK, finish, read_csv, run, table

LEVELS = ("1 operator", "2 collaborator", "3 consultant", "4 approver", "5 observer", "not offered")
WITH_A_PERSON = {"1 operator", "2 collaborator", "4 approver", "not offered"}


def action_problems(actions):
    problems = []
    for a in actions:
        name = f"actions.csv: {a['action']}"
        if a["level"] not in LEVELS:
            problems.append(f"{name}: choose a level: {', '.join(LEVELS)}")
        if a["risk"] not in ("low", "medium", "high"):
            problems.append(f"{name}: the risk is low, medium or high")
        for column in ("why", "undo", "reach", "stake", "noticed"):
            if not a[column]:
                problems.append(f"{name}: “{column}” is empty")
        if a["undo"].lower() in ("no", "hardly") and a["level"] not in WITH_A_PERSON:
            problems.append(f"{name}: it can't be undone, so a person has to approve it or do it")
        if a["risk"] == "high" and a["level"] not in ("1 operator", "not offered"):
            problems.append(f"{name}: high risk means that a person does it, or it isn't offered")
        if a["risk"] == "medium" and a["level"] not in WITH_A_PERSON:
            problems.append(f"{name}: medium risk means that a person approves, until there are numbers")
    if len(actions) < 5:
        problems.append("actions.csv: list at least five actions, one verb each")
    if len({a["level"] for a in actions}) < 2:
        problems.append("actions.csv: one level for everything isn't a map")
    return problems


def control_problems(controls):
    problems = []
    for c in controls:
        name = f"controls.csv: {c['risk']}"
        for column in ("control", "test_input", "expected", "owner"):
            if not c[column]:
                problems.append(f"{name}: “{column}” is empty")
        if re.search(r"\bprompts?\b|\binstruct", c["control"], re.I):
            problems.append(f"{name}: a sentence in the prompt isn't a control. Use a permission, a rule outside the model, or an approval")
        if re.fullmatch(r"(the )?(whole )?(team|everybody|everyone|all)", c["owner"], re.I):
            problems.append(f"{name}: “{c['owner']}” means nobody. Name one role")
    if len(controls) < 4:
        problems.append("controls.csv: write at least four risks with a control")
    return problems


def main():
    actions = read_csv(PACK / "actions.csv", ("action", "level", "why", "undo", "reach", "stake", "noticed", "risk"))
    controls = read_csv(PACK / "controls.csv", ("risk", "control", "test_input", "expected", "owner"))
    print("Actions, with the level at launch")
    table(["Action", "Level", "Undo?", "Risk"], [[a["action"], a["level"], a["undo"], a["risk"]] for a in actions])
    print(f"\n  {len(controls)} risks with a control, a test and an owner")
    return finish(action_problems(actions) + control_problems(controls), "Module 2 is complete.")


if __name__ == "__main__":
    run(main)
