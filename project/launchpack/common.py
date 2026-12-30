"""Small helpers that every part of the tool shares."""
import csv
import json
import math
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PACK = ROOT / "pack"


class PackError(Exception):
    """Something in the pack can't be read. The message says what to repair."""


def read_text(path):
    try:
        return path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        raise PackError(f"{path.relative_to(ROOT)} isn't there yet") from None
    except UnicodeDecodeError:
        raise PackError(f"{path.relative_to(ROOT)} isn't UTF-8. Save it again as CSV UTF-8 or as plain text") from None


def read_csv(path, columns):
    """Rows as dictionaries. Accepts the semicolons that some spreadsheets write."""
    lines = read_text(path).splitlines()
    if not lines:
        raise PackError(f"{path.relative_to(ROOT)} is empty")
    separator = ";" if lines[0].count(";") > lines[0].count(",") else ","
    rows = [{(k or "").strip(): (v or "").strip() if not isinstance(v, list) else "" for k, v in row.items()}
            for row in csv.DictReader(lines, delimiter=separator)]
    missing = [c for c in columns if rows and c not in rows[0]]
    if missing:
        raise PackError(f"{path.relative_to(ROOT)}: missing column {', '.join(missing)}")
    return [row for row in rows if any(row.values())]


def read_json(path):
    try:
        return json.loads(read_text(path))
    except json.JSONDecodeError as error:
        raise PackError(f"{path.relative_to(ROOT)}: line {error.lineno} can't be read ({error.msg})") from None


def number(text, where):
    try:
        return float(str(text).replace("%", ""))
    except ValueError:
        raise PackError(f"{where}: “{text}” isn't a number") from None


def sections(path):
    """The text under each ## heading of a Markdown file."""
    found, name = {}, None
    for line in read_text(path).splitlines():
        if line.startswith("## "):
            name = re.sub(r"^\d+\.\s*", "", line[3:]).strip().lower()
            found[name] = ""
        elif name:
            found[name] += line + "\n"
    return found


def check_sections(path, wanted):
    """Every wanted heading is there, has text, and has no blank left to fill in."""
    found, problems = sections(path), []
    for name in wanted:
        text = found.get(name.lower())
        if text is None:
            problems.append(f"{path.name}: the section “{name}” is missing")
        elif not text.strip():
            problems.append(f"{path.name}: the section “{name}” is empty")
        elif re.search(r"\[[^\]\n]*\](?!\()", text):
            problems.append(f"{path.name}: “{name}” still has a [blank] to fill in")
    return problems


def wilson(passed, cases):
    """The likely range of the true pass rate, 95%."""
    if not cases:
        raise PackError("no cases to work with")
    middle, z = passed + 1.92, 1.96
    spread = z * math.sqrt(passed * (cases - passed) / cases + 0.96)
    return max(0.0, (middle - spread) / (cases + 3.84)), min(1.0, (middle + spread) / (cases + 3.84))


def fixed(value, digits):
    """Round halves up, as people and spreadsheets do."""
    return f"{math.floor(value * 10 ** digits + 0.5 + 1e-9) / 10 ** digits:.{digits}f}"


def share(value):
    return f"{fixed(value * 100, 0)}%"


def of(passed, cases):
    low, high = wilson(passed, cases)
    return f"{passed} of {cases} ({share(passed / cases)}, likely range {share(low)} to {share(high)})"


def table(head, rows):
    rows = [[str(cell) for cell in row] for row in rows]
    widths = [max(len(row[i]) for row in [head, *rows]) for i in range(len(head))]
    for row in [head, ["-" * w for w in widths], *rows]:
        print("  " + "  ".join(cell.ljust(w) for cell, w in zip(row, widths)).rstrip())


def finish(problems, good):
    """Print the verdict of one part and give the exit code: 0 is fine, 1 means there is something to repair."""
    print()
    for problem in problems:
        print(f"  [FIX] {problem}")
    if not problems:
        print(f"  [ OK ] {good}")
    return 1 if problems else 0


def run(main):
    """Run a command and turn an expected error into one readable line."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except PackError as error:
        print(f"  [FIX] {error}")
        sys.exit(2)
