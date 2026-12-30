# 06 · Finish and compare

**Time:** 90 minutes · **Goal:** a pack that somebody else can read without you.

## Step 6.1: everything at once

```bash
python ../check.py all
```

```text
Module 5
  [ OK ] all files are there
  [ OK ] your pieces: gates.csv, thresholds.csv, rollback-plan.md, stage-2-results.json, recommendation.md

The whole pack
  [ OK ] the report agrees with your recommendation
  [ OK ] the tests of the tool

ALL CHECKS PASSED.
```

## Step 6.2: put it next to ours

```bash
python ../compare.py
```

It lists every level, verdict, group and number that differs. With our own pieces, it ends like this:

```text
Levels of the actions
  7 of 7 are the same

Verdicts on version 1
  30 of 30 are the same

Groups of failures
  30 of 30 are the same

Harm of each failure
  5 of 5 are the same

Thresholds
  5 of 5 are the same

Decisions
  needed: 27
  of: 30
  cost_of_a_failure: 1.0
  slow_limit_seconds: 8
  chosen: medium

NO DIFFERENCE in any verdict, level or number.
```

A difference isn't a mistake. For each one, write one sentence: why do you see it differently? If you can't, look at the case again.

## Step 6.3: the 90 minutes of the capstone

| Minutes | What |
|---:|---|
| 10 | Lay it out. Which piece is the weakest? |
| 20 | Make the numbers agree. The pass rate, the limit and the cost stand in several files |
| 30 | Close the largest gap. Usually it's the hostile cases or the stop condition |
| 20 | Write the recommendation again, from the evidence |
| 10 | Read it as a sceptic. For each sentence: how do you know? |

## Step 6.4: score it

Use the table in [COURSE.md](../../COURSE.md#how-the-work-is-scored). Better: swap packs with a colleague. 70 of 100 points, and the three gates.

Want a second pair of eyes? `skills/review-pack/` is a small skill for an AI assistant. It reads the pack as a sceptic and lists what has no evidence. It's optional, and it doesn't decide anything.

## Step 6.5: hand it in

- [ ] `pack/`, complete
- [ ] the output of `python -m launchpack.report`
- [ ] no real names, orders or tickets, in any file

Want to keep it in your own copy of this repository? Take the last line out of the root `.gitignore`. It leaves learner folders out on purpose.
