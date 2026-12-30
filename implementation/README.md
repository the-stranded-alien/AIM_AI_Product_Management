# Start here

You build your own launch pack in `implementation/learner-pack`, module by module. The finished one is in [project/](../project). Look at it when you're stuck, or at the end.

## Three ways to work

| Way | For whom | What you need |
|---|---|---|
| **With the tool** | most people. You edit text files, and a checker tells you what's missing | Python 3.10 or newer |
| **With sheets only** | you don't want a terminal | the Excel and Word files in `project/templates/` |
| **Look first** | you teach this, or have 15 minutes | [guide 7](./guide/07-run-the-finished-project.md) |

## The guides

| Guide | Time | You make |
|---|---:|---|
| [00 Set up](./guide/00-setup.md) | 10 min | your folder |
| [01 Module 1: value](./guide/01-module-1.md) | 30 min | backlog, brief |
| [02 Module 2: autonomy and risk](./guide/02-module-2.md) | 30 min | actions, controls |
| [03 Module 3: evaluation set](./guide/03-module-3.md) | 75 min | verdicts, groups, rubrics, criterion |
| [04 Module 4: cost and model](./guide/04-module-4.md) | 40 min | cost sheet, memo |
| [05 Module 5: launch and learning](./guide/05-module-5.md) | 30 min | gates, thresholds, rollback, recommendation |
| [06 Finish and compare](./guide/06-finish-and-compare.md) | 90 min | the capstone |
| [07 Run the finished project](./guide/07-run-the-finished-project.md) | 15 min | nothing, you look |
| [08 A round in the sheets](./guide/08-walkthrough-sheets.md) | 20 min | the same without a terminal |

Need help? [Commands on macOS and Windows](./guide/COMMANDS-macOS-vs-Windows.md) · [Troubleshooting](./guide/TROUBLESHOOTING.md)

## The three helpers

```bash
python ../../build_stage.py 2 .            # prepares module 2: data, tool, empty forms
python ../check.py 2                       # checks modules 1 and 2
python ../compare.py                       # puts your pack next to ours
```

They never overwrite your work. If you're stuck, `python ../../build_stage.py 2 . --answers` brings the finished pieces. Where you've already written something, they go into the folder `answers/` instead.
