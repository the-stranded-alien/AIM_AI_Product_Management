"""Check your launch pack, module by module. Run it from inside implementation/learner-pack:

    python ../check.py 1      checks module 1
    python ../check.py 3      checks modules 1, 2 and 3
    python ../check.py all    checks everything, with the report and the tests

It works offline. It checks whether your pack is complete and agrees with itself.
It can't check whether your judgement is good. For that, use compare.py and the table in COURSE.md.
"""
import argparse
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from build_stage import GIVEN, REFERENCE, YOURS  # noqa: E402

PARTS = {1: "value", 2: "risk", 3: "evalset", 4: "cost", 5: "rollout"}
OK, BAD = "[ OK ]", "[FAIL]"


def same(a, b):
    """Windows line endings don't count as a change."""
    return a.read_bytes().replace(b"\r\n", b"\n") == b.read_bytes().replace(b"\r\n", b"\n")


def command(folder, *args):
    return subprocess.run([sys.executable, "-B", "-m", *args], cwd=folder, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)


def show(label, result):
    good = result.returncode == 0
    print(f"  {OK if good else BAD} {label}")
    if not good:
        lines = [line for line in (result.stdout + result.stderr).splitlines() if "[FIX]" in line]
        for line in lines or (result.stdout + result.stderr).strip().splitlines()[-6:]:
            print(f"         {line.strip()}")
    return good


def check(module, folder):
    print(f"\nModule {module}")
    good = True
    for name in (*GIVEN[module], *YOURS[module]):
        mine = folder / name
        if not mine.is_file():
            print(f"  {BAD} {name} is missing. Run build_stage.py {module}")
            good = False
        elif name in GIVEN[module] and not name.startswith("templates/") and not same(mine, REFERENCE / name):
            print(f"  {BAD} {name} was changed. It belongs to the tool. Delete it and run build_stage.py {module}")
            good = False
    if not good:
        return False
    print(f"  {OK} all files are there")
    return show(f"your pieces: {', '.join(Path(n).name for n in YOURS[module])}", command(folder, f"launchpack.{PARTS[module]}"))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("module", choices=[*map(str, PARTS), "all"])
    parser.add_argument("--folder", type=Path, default=Path.cwd(), help="your folder, if you aren't in it")
    args = parser.parse_args()
    folder = args.folder.resolve()
    if not (folder / "pack").is_dir():
        parser.exit(2, f"There is no folder “pack” in {folder}. Go into implementation/learner-pack first.\n")
    last = 5 if args.module == "all" else int(args.module)
    good = all([check(module, folder) for module in range(1, last + 1)])
    if args.module == "all" and good:
        print("\nThe whole pack")
        good = all([show("the report agrees with your recommendation", command(folder, "launchpack.report")),
                    show("the tests of the tool", command(folder, "unittest", "discover", "-s", "tests"))])
    print(f"\n{'ALL CHECKS PASSED.' if good else 'Something is left to do. Repair the first [FAIL], then run this again.'}")
    return 0 if good else 1


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())
