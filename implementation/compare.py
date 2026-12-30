"""Put your pack next to the finished one. Run it from inside implementation/learner-pack:

    python ../compare.py

A difference isn't a mistake. It is a place where you should be able to say why.
"""
import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
REFERENCE = HERE.parent / "project" / "pack"


def rows(folder, name, key):
    lines = (folder / name).read_text(encoding="utf-8-sig").splitlines()
    separator = ";" if lines[0].count(";") > lines[0].count(",") else ","
    return {(row[key] or "").strip(): row for row in csv.DictReader(lines, delimiter=separator)}


def column(title, name, key, value, mine):
    yours, ours = rows(mine, name, key), rows(REFERENCE, name, key)
    print(f"\n{title}")
    shared = [k for k in ours if k in yours]
    different = [(k, yours[k][value], ours[k][value]) for k in shared if (yours[k][value] or "").strip() != ours[k][value].strip()]
    print(f"  {len(shared) - len(different)} of {len(ours)} are the same")
    for name_, a, b in different:
        print(f"  {name_}: you say “{a}”, we say “{b}”")
    for title_, names in (("Only in ours", [k for k in ours if k not in yours]), ("Only in yours", [k for k in yours if k not in ours])):
        if names:
            print(f"  {title_}: {'; '.join(names)}")
    return len(different) + abs(len(ours) - len(shared)) + len(yours) - len(shared)


def main():
    mine = Path.cwd() / "pack"
    if not mine.is_dir():
        sys.exit("There is no folder “pack” here. Go into implementation/learner-pack first.")
    if mine.resolve() == REFERENCE.resolve():
        sys.exit("This is the finished pack itself. Run the command in your own folder.")
    total = 0
    try:
        total += column("Levels of the actions", "actions.csv", "action", "level", mine)
        total += column("Verdicts on version 1", "labels.csv", "case", "verdict", mine)
        total += column("Groups of failures", "labels.csv", "case", "group", mine)
        total += column("Harm of each failure", "taxonomy.csv", "failure", "harm", mine)
        total += column("Thresholds", "thresholds.csv", "number", "threshold", mine)
        print("\nDecisions")
        for name, keys in (("launch-criterion.json", ("needed", "of")), ("cost-sheet.json", ("cost_of_a_failure", "slow_limit_seconds", "chosen"))):
            yours, ours = (json.loads((folder / name).read_text(encoding="utf-8-sig")) for folder in (mine, REFERENCE))
            for key in keys:
                same = yours.get(key) == ours[key]
                total += not same
                print(f"  {key}: {yours.get(key)}{'' if same else f', we say {ours[key]}'}")
    except (OSError, KeyError, ValueError) as error:
        sys.exit(f"\nThis part isn't ready to compare: {error}. Run check.py first.")
    print(f"\n{'NO DIFFERENCE in any verdict, level or number.' if not total else f'''{total} DIFFERENCE{'S' if total > 1 else ''}. For each one, say why, or change your mind.'''}")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    main()
