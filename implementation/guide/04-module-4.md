# 04 · Module 4: cost, speed and model

**Time:** 40 minutes · **Video:** module 4 (60 minutes) · **Files:** `pack/cost-sheet.json`, `pack/memo.md`

**Goal:** a decision for one model, on one page, that a colleague can check.

## Before you start

- [ ] `python ../check.py 3` passes.
- [ ] `python ../../build_stage.py 4 .`

## The ideas

- A request isn't a result. Count finished tasks.
- The order is: zero rules, quality, speed, cost.
- Mark what is assumed. Otherwise a guess becomes a fact in two meetings.

## Step 4.1: fill in the cost sheet

Open `pack/cost-sheet.json`. Four things are missing:

| Field | Meaning | Ours |
|---|---|---|
| `cost_of_a_failure` | dollars to repair one wrong draft | `1.0`, an estimate |
| `slow_limit_seconds` | the time that 9 of 10 replies must stay under | `8` |
| `assumed` | the names of the fields that are guesses | three of them |
| `chosen` | `small`, `medium` or `large` | decide after step 4.3 |

Put `medium` for now. The tool needs a value.

## Step 4.2: one ticket, worked out

```bash
python -m launchpack.cost example
```

```text
Assumed pass rates, and 1.00 dollars for each failure
                           Medium  Small
  -----------------------  ------  ------
  Model cost of a ticket   0.0170  0.0009
  Share of failures        8%      20%
  Cost of failures         0.080   0.200
  Completed task, dollars  0.097   0.201
  The small model wins if its pass rate is less than 1.6 points lower
  In a month: 102 dollars for the medium model, 480 for its failures
  With 5,000 stored tokens, a ticket on the medium model costs 0.0075 dollars

  [ OK ] Worked out.
```

> 🎓 **Explain it:** 6,000 tokens in at 2 dollars a million are 1.2 cents. 500 out at 10 dollars are half a cent. Together 1.7 cents. The eight failures in 100 tickets cost 8 cents a ticket, nearly five times as much.

Now play, one change at a time:

```bash
python -m launchpack.cost example --pass-rates 92 90
python -m launchpack.cost example --pass-rates 92 91
python -m launchpack.cost example --failure 0.10
```

At which point does the small model win?

## Step 4.3: three models, your 30 cases

```bash
python -m launchpack.cost models
```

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

Read it from top to bottom. The small one is out before its price is discussed. The large one is one case better, which 30 cases can't show, and too slow for your limit.

> 🎓 **Explain it:** these results were written for the course. Real models would give other numbers. The *order of the questions* is what you take home.

## Step 4.4: the memo

`pack/memo.md`, one page. The decision is the first sentence. Under "What we don't know", write down every field from `assumed`. Under "What would change our mind", write results with numbers.

## Step 4.5: check

```bash
python ../check.py 4
```

```text
Module 4
  [ OK ] all files are there
  [ OK ] your pieces: cost-sheet.json, memo.md

ALL CHECKS PASSED.
```

## Teaching notes

- Ask which model is cheaper *before* you show the table. Most people look at the price list.
- The prices are from 29 December 2026. Look them up before you teach this, and say the date aloud.

## Think

1. What does one wrong reply really cost in your team? Who would know?
2. Which result would make you switch to the large model?

**Next:** [module 5](./05-module-5.md)
