# 00 · Set up

**Time:** 10 minutes · **Goal:** a folder of your own, and a checker that answers.

## Before you start

- [ ] You have this repository on your computer (green button **Code**, then **Download ZIP**, or `git clone`).
- [ ] You know how to open a terminal: **Terminal** on macOS, **PowerShell** on Windows.

## Step 0.1: is Python there?

```bash
python --version
```

**Expected:** `Python 3.10` or a higher number. On macOS, type `python3 --version`, and `python3` everywhere else too.

Nothing there? Install it from [python.org](https://www.python.org/downloads/). On Windows, tick **Add python.exe to PATH** in the installer. Then open a new terminal.

## Step 0.2: make your folder

Go into the folder of this repository. Then:

```bash
mkdir -p implementation/learner-pack
python build_stage.py 1 implementation/learner-pack
cd implementation/learner-pack
```

On Windows, the first line is `mkdir implementation\learner-pack`.

**Expected:**

```text
  new form  pack/backlog.csv
  new form  pack/feature-brief.md
Module 1 is ready in …/implementation/learner-pack
```

## Step 0.3: meet the checker

```bash
python ../check.py 1
```

**Expected:** many lines with `[FIX]`. That's right, because you haven't written anything yet. The checker says what's missing, one line for each gap.

## How to edit the files

- **`.md`** is plain text. Any editor works: VS Code, TextEdit (as plain text), Notepad.
- **`.csv`** is a table. Open it in Excel, Numbers, LibreOffice or Google Sheets. **Save it as CSV UTF-8 again**, not as `.xlsx`. In a text editor, put quotes around a cell that has a comma in it.
- **`.json`** is a list of settings. Change only what stands after the colon, and leave the commas alone.

> 🎓 **Explain it:** why text files, and not one nice document? Because two versions of a text file can be compared line by line. In three months, somebody will ask who changed the threshold.

**Done?** Go on with [module 1](./01-module-1.md).
