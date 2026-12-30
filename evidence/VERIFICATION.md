# What was tested

Tested on 30 December 2026, on macOS, with Python 3.14 and 3.12. The outputs below come from real runs of the commands.

## Results

| Check | Command | Result |
|---|---|---|
| Finished pack | `python -m unittest discover -s tests` in `project/` | 17 tests pass |
| Report, go | `python -m launchpack.report` | all five criteria met, exit code 0 |
| Report, no-go | the same with the second sample | three criteria not met, "not yet" fits, exit code 0 |
| Wrong recommendation | no-go results with the "go" text | `gate 3`, exit code 1 |
| Empty folder, module by module | `build_stage.py` 1 to 5 | each module complains while the forms are empty, and passes with the finished pieces |
| Complete learner folder | `python ../check.py all` | all checks pass |
| Comparison | `python ../compare.py` | no difference with the finished pieces |

```text
Ran 17 tests

OK
```

```text
Module 1
  [ OK ] all files are there
  [ OK ] your pieces: backlog.csv, feature-brief.md

Module 2
  [ OK ] all files are there
  [ OK ] your pieces: actions.csv, controls.csv

Module 3
  [ OK ] all files are there
  [ OK ] your pieces: labels.csv, taxonomy.csv, rubrics.md, launch-criterion.json

Module 4
  [ OK ] all files are there
  [ OK ] your pieces: cost-sheet.json, memo.md

Module 5
  [ OK ] all files are there
  [ OK ] your pieces: gates.csv, thresholds.csv, rollback-plan.md, stage-2-results.json, recommendation.md

The whole pack
  [ OK ] the report agrees with your recommendation
  [ OK ] the tests of the tool

ALL CHECKS PASSED.
```

## What each control is worth

Nine requests to the pretend refund tool. "Paid by mistake" counts requests that should have been refused or passed to a person.

```text
  Controls      Ends as it should  Paid by mistake  Rupees lost
  ------------  -----------------  ---------------  -----------
  prompt only   3 of 9             6                7,109
  limit         4 of 9             3                648
  limit + item  7 of 9             2                158
  full          9 of 9             0                0
```

## Three models on the same 30 cases

```text
Version 2 on three models, the same 30 cases
                                     Small             Medium             Large
  ---------------------------------  ----------------  -----------------  ---------------
  Model                              Claude Haiku 5.5  Claude Sonnet 5.6  Claude Opus 5.6
  Passed                             24 of 30          27 of 30           28 of 30
  Likely range                       63% to 90%        74% to 97%         79% to 98%
  Zero rules                         broken            kept               kept
  Typical seconds                    1.4               3.2                5.8
  Slow seconds (9 of 10 are faster)  3.0               6.5                12.0
  Model cost of a ticket             0.0009            0.0170             0.0340
  Completed task, dollars            0.201             0.117              0.101
  small: out, a zero rule is broken (H28, R22)
  large: out, 12.0 seconds on the slow side, and the limit is 8
  Left: medium. You chose: medium

  [ OK ] Worked out.
```

The verdicts and seconds in this table are **invented**. The table shows that the arithmetic and the rules work. It says nothing about the real models with these names.

## What wasn't tested

- **No AI model was run.** The replies, the verdicts of the judge and the results of the three models were written for this course.
- **Windows** wasn't tested. The commands for it are written from the documentation of PowerShell and Python.
- **Google Sheets** wasn't tested. The Excel files were made and opened with LibreOffice.
- **No learner has taken the course in this form yet.** The times for the exercises are estimates.
- The slides were looked at in LibreOffice, not in PowerPoint.

## Reports

- [report-go.txt](./report-go.txt) and [report-no-go.txt](./report-no-go.txt)
- [evalset-v1.txt](./evalset-v1.txt)
- [refund-tool.txt](./refund-tool.txt)
