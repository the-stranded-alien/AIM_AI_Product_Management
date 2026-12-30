# Troubleshooting

## The terminal

| You see | It means | Do this |
|---|---|---|
| `command not found: python` | macOS calls it `python3` | type `python3` |
| Windows opens the Microsoft Store | Python isn't installed | install it from python.org, tick **Add python.exe to PATH**, open a new window |
| `No module named launchpack` | you're in another folder | `cd implementation/learner-pack`, or `cd project` |
| `No module named launchpack.evalset` | that module isn't prepared yet | `python ../../build_stage.py 3 .` |
| `can't open file '../check.py'` | you're one folder too high or too low | `pwd` must end in `learner-pack` |

## `build_stage.py`

| Message | Do this |
|---|---|
| `module 1 isn't complete: … is missing` | prepare the earlier module first |
| `… was changed. It belongs to the tool` | rename your copy, then run it again |
| `choose a folder of your own` | you named `project/`. It stays as it is |

## `check.py`

| Message | Do this |
|---|---|
| `still has a [blank] to fill in` | a text in square brackets is left in that section |
| `the section “…” is missing` | a `##` heading was changed. Copy it from the form in `implementation/starters/` |
| `missing column …` | the first line of the CSV was changed. Copy it from `implementation/starters/` |
| `isn't UTF-8` | save the file again as **CSV UTF-8** |
| `write pass or fail, not “Pass”` | small letters |
| `line 7 can't be read` (JSON) | usually a comma is missing at the end of the line before, or there is one too many after the last |
| `the hypothesis needs a number for today and a target` | write digits, "6 minutes" instead of "six minutes" |
| `a sentence in the prompt isn't a control` | the control begins with the prompt. Use a permission, a rule or an approval |
| `gate 3: … says go, and your own criteria say the opposite` | either the evidence or the sentence is wrong. Never the criterion |

## Spreadsheets

- **Excel turns 5-10 into a date.** Format the column as text, or edit the CSV in a text editor.
- **Everything is in one column.** Your spreadsheet expects semicolons. That's fine: the tool reads both. Use *Data → From text* to open it.
- **You've saved an `.xlsx`.** The tool reads only the `.csv`. Save it again in that format, under the old name.

## Start one piece again

Copy the empty form over it, for example:

```bash
cp ../starters/pack/memo.md pack/memo.md
```

On Windows: `Copy-Item ..\starters\pack\memo.md pack\memo.md`
