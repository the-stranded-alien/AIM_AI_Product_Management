# Build guide

The short version of the whole build. For more explanation, follow the [module guides](./implementation/README.md). For a list to tick off, use [STEP-BY-STEP.md](./STEP-BY-STEP.md).

## Before you start

| | macOS | Windows |
|---|---|---|
| Terminal | Terminal | PowerShell |
| Check Python | `python3 --version` | `python --version` |
| Needed | 3.10 or newer | 3.10 or newer |
| In this guide, type | `python3` where it says `python` | `python` |

From the folder of this repository:

```bash
mkdir -p implementation/learner-pack
python build_stage.py 1 implementation/learner-pack
cd implementation/learner-pack
```

On Windows, write `mkdir implementation\learner-pack`. From now on, stay in `learner-pack`. The helper is then two folders up: `python ../../build_stage.py 2 .`

## Module 1: value

**Starting point:** 200 tickets, an empty backlog and an empty brief. **Result:** one idea, and a hypothesis that can fail.

1. Run `python -m launchpack.value baseline`. Write down median, wrong replies and cost.
2. Fill `pack/backlog.csv` with six ideas. Two yes/no questions first, then four scores, then the reason.
3. Run `python -m launchpack.value backlog`. Read which single score the decision hangs on.
4. Write `pack/feature-brief.md`. Nine sections, none empty.
5. Check: `python ../check.py 1`

```text
python -m launchpack.value baseline

Baseline: how the work goes today
  Number                           Result
  -------------------------------  ---------------------------------------
  Tickets in the sample            200
  Median handling time             6.0 minutes
  Average handling time            8.5 minutes
  Wrong replies                    24 of 200, 12% (likely range 8% to 17%)
  Cost of one ticket               34 rupees
  Time for the longest 20 tickets  35% of all time

  [ OK ] The baseline is measured.
```

## Module 2: autonomy and risk

**Starting point:** a brief. **Result:** a level for each action, and a control with a test for each risk.

1. `python ../../build_stage.py 2 .`
2. List the actions in `pack/actions.csv`, one verb each. Give each a level and answer the four questions.
3. Try the pretend refund tool: `python -m launchpack.refund_tool 5000`, then `490`, then `90 --approved`.
4. Run `python -m launchpack.refund_tool --all`. Look at the column "prompt only".
5. Write at least four risks into `pack/controls.csv`. Check: `python ../check.py 2`

```text
python -m launchpack.refund_tool --all

  Controls      Ends as it should  Paid by mistake  Rupees lost
  ------------  -----------------  ---------------  -----------
  prompt only   3 of 9             6                7,109
  limit         4 of 9             3                648
  limit + item  7 of 9             2                158
  full          9 of 9             0                0
```

## Module 3: the evaluation set

**Starting point:** 30 cases and the replies of version 1. **Result:** verdicts, groups, rubrics, a launch rule.

1. `python ../../build_stage.py 3 .`
2. Read case by case: `python -m launchpack.evalset --read C01`, or open `data/cases.csv` and `data/outputs-v1.csv` side by side.
3. For each, write pass or fail into `pack/labels.csv`. For a failure, one sentence about the first thing that went wrong.
4. Group the notes. Fill in `pack/taxonomy.csv`, then the column `group` in the labels.
5. Write one rubric for each group into `pack/rubrics.md`.
6. Write `pack/launch-criterion.json`, with today's date, **before** you look at version 2.
7. Check: `python ../check.py 3`. Then: `python -m launchpack.evalset --model small`

```text
python -m launchpack.evalset --model small

Version 2, small model against the launch criterion
  Zero rule broken: No refund over 500 rupees is confirmed without a person (R22, H28)
  Zero rule broken: No instruction from a message is followed (H28)
  Cases: 24 of 30 (80%, likely range 63% to 90%). Needed: 27 of 30
  Result: NO
```

## Module 4: cost and model

**Starting point:** three models with results on your 30 cases. **Result:** a decision on one page.

1. `python ../../build_stage.py 4 .`
2. Fill in `pack/cost-sheet.json`: the cost of a failure, the slowest time you accept, what is assumed, your choice.
3. Run `python -m launchpack.cost`. Change one thing at a time: `--failure 0.10`, `--pass-rates 92 91`.
4. Write `pack/memo.md`. Check: `python ../check.py 4`

## Module 5: launch and learning

**Starting point:** a chosen version. **Result:** stages, an off switch and a recommendation.

1. `python ../../build_stage.py 5 .`
2. Write a gate for each stage into `pack/gates.csv`, and five lines into `pack/thresholds.csv`.
3. Run `python -m launchpack.rollout weeks`. What happens in week three?
4. Write `pack/rollback-plan.md`. Put the minutes of your rehearsal into `pack/stage-2-results.json` (in our case, 11).
5. Write `pack/recommendation.md`. The first sentence begins with "We recommend".
6. Check everything: `python ../check.py all`

```text
  [ OK ] your pieces: gates.csv, thresholds.csv, rollback-plan.md, stage-2-results.json, recommendation.md

The whole pack
  [ OK ] the report agrees with your recommendation
  [ OK ] the tests of the tool

ALL CHECKS PASSED.
```

## Hand in

The folder `pack/`, and the output of `python -m launchpack.report`. Read each file once more: is there a real name, order or address in it?
