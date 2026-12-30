"""Prepare one module in your folder.

    python build_stage.py 1 implementation/learner-pack             the data, the tool and empty forms
    python build_stage.py 1 implementation/learner-pack --answers   the finished pieces, if you are stuck

It never overwrites your work. A finished piece goes next to yours, into the folder answers/.
"""
import argparse
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
REFERENCE = ROOT / "project"
STARTERS = ROOT / "implementation" / "starters"

GIVEN = {  # the data and the tool: copied, never typed
    1: (".gitignore", "AGENTS.md", "launchpack/__init__.py", "launchpack/common.py", "launchpack/value.py",
        "data/tickets.csv", "templates/ticket-log.xlsx", "templates/backlog.xlsx", "templates/feature-brief.docx"),
    2: ("launchpack/risk.py", "launchpack/refund_tool.py", "data/orders.csv", "templates/autonomy-and-risk.xlsx"),
    3: ("launchpack/evalset.py", "data/cases.csv", "data/outputs-v1.csv", "data/reviewers-v1.csv", "data/models-v2.csv",
        "templates/eval-set.xlsx"),
    4: ("launchpack/cost.py", "data/prices.csv", "templates/cost-per-task.xlsx", "templates/three-models.xlsx"),
    5: ("launchpack/rollout.py", "launchpack/report.py", "data/weeks.csv", "data/stage-2-no-go.json", "data/recommendation-no-go.md",
        "skills/review-pack/SKILL.md", "tests/test_tool.py", "templates/launch-dashboard.xlsx", "templates/rollout-and-rollback.docx"),
}
YOURS = {  # what you write
    1: ("pack/backlog.csv", "pack/feature-brief.md"),
    2: ("pack/actions.csv", "pack/controls.csv"),
    3: ("pack/labels.csv", "pack/taxonomy.csv", "pack/rubrics.md", "pack/launch-criterion.json"),
    4: ("pack/cost-sheet.json", "pack/memo.md"),
    5: ("pack/gates.csv", "pack/thresholds.csv", "pack/rollback-plan.md", "pack/stage-2-results.json", "pack/recommendation.md"),
}


def copy(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


def build(stage, folder, answers=False):
    if folder == ROOT or folder == REFERENCE or REFERENCE in folder.parents:
        raise ValueError("choose a folder of your own, for example implementation/learner-pack")
    for earlier in range(1, stage):
        for name in (*GIVEN[earlier], *YOURS[earlier]):
            if not (folder / name).is_file():
                raise ValueError(f"module {earlier} isn't complete: {name} is missing")
    for name in GIVEN[stage]:
        target = folder / name
        if target.exists() and target.read_bytes() != (REFERENCE / name).read_bytes():
            raise ValueError(f"{name} was changed. It belongs to the tool: rename your copy, then run this again")
    for name in GIVEN[stage]:
        copy(REFERENCE / name, folder / name)
    for name in YOURS[stage]:
        target, starter, finished = folder / name, STARTERS / name, REFERENCE / name
        untouched = not target.exists() or target.read_bytes() == starter.read_bytes()
        if not answers:
            print(f"  {'new form ' if not target.exists() else 'kept     '} {name}")
            if not target.exists():
                copy(starter, target)
        elif untouched:
            copy(finished, target)
            print(f"  finished  {name}")
        elif target.read_bytes() != finished.read_bytes():
            copy(finished, folder / "answers" / Path(name).name)
            print(f"  kept      {name}, and the finished one is in answers/{Path(name).name}")
    print(f"Module {stage} is ready in {folder}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("module", choices=GIVEN, type=int)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--answers", action="store_true", help="copy the finished pieces of this module")
    args = parser.parse_args()
    try:
        build(args.module, args.folder.resolve(), args.answers)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
