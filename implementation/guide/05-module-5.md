# 05 · Module 5: launch and learning

**Time:** 30 minutes · **Video:** module 5 (50 minutes) · **Files:** `pack/gates.csv`, `pack/thresholds.csv`, `pack/rollback-plan.md`, `pack/stage-2-results.json`, `pack/recommendation.md`

**Goal:** a launch that can be stopped, and one sentence for Friday.

## Before you start

- [ ] `python ../check.py 4` passes.
- [ ] `python ../../build_stage.py 5 .`

## The ideas

- A stage has a gate: a number, a window, an owner.
- The trigger is decided before the first week, not in the meeting.
- An off switch that nobody has tried isn't one.
- The assistant can stay the same and still get worse.

## Step 5.1: gates

Open `pack/gates.csv`. The five stages are there. Write who sees it, the gate, the window and the owner. "Looks stable" has no number, and the checker will say so.

## Step 5.2: five lines

Open `pack/thresholds.csv`. Ours: quality at least 0.90, refunds over the limit at most 0, cost at most 0.15 dollars, use at least 0.60, speed at most 8 seconds. Every number has an owner.

```bash
python -m launchpack.rollout weeks
```

```text
Four weeks against your thresholds
  Week  Sample passes    Over limit  Cost  Used  Slow  Crossed             What to do
  ----  ---------------  ----------  ----  ----  ----  ------------------  ----------
  1     94 of 100 (94%)  0           0.11  71%   6.3   -                   go on
  2     92 of 100 (92%)  0           0.12  73%   6.4   -                   go on
  3     86 of 100 (86%)  0           0.18  58%   6.6   quality, cost, use  ROLL BACK
  4     70 of 75 (93%)   0           0.12  70%   6.4   -                   go on

  [ OK ] Worked out.
```

Now move the first line:

```bash
python -m launchpack.rollout weeks --quality 85
python -m launchpack.rollout weeks --quality 93
python -m launchpack.rollout weeks --over-limit 1
```

> 🎓 **Explain it:** with 85, nobody goes back in week three, although something is broken. With 93, week two already sounds the alarm, perhaps only by bad luck. Every line is a compromise. What matters is that it's drawn before.

## Step 5.3: can people carry it?

```text
python -m launchpack.rollout --handed-over 15

  200 tickets a day, 15% handed over: 30 cases a day, 6 hours at 12 minutes each
```

Six hours a day. Does somebody have them?

## Step 5.4: the rollback plan

Fill in `pack/rollback-plan.md`. For "Rehearsal", play it with a colleague: who presses which button, and what if that person is on a train? Then write the minutes into `pack/stage-2-results.json`. In our case, the second try took `11`.

## Step 5.5: the recommendation

One page in `pack/recommendation.md`. Begin with "We recommend". Then the criteria next to the results. Then the strongest point **against** your own proposal.

```bash
python -m launchpack.report
```

```text
Launch pack: criteria and results

  Criterion                                          Result                                   Met?
  -------------------------------------------------  ---------------------------------------  ----
  No zero rule is broken                             none broken                              yes
  At least 27 of 30 cases pass                       27 of 30 (90%, likely range 74% to 97%)  yes
  At least 90 of 100 drafts pass inside the company  93 of 100                                yes
  People use at least 60% of the drafts              71%                                      yes
  Switched off in at most 15 minutes                 11 minutes                               yes

  Model: Claude Sonnet 5.6. Completed task: 0.117 dollars, with an assumed cost for each failure
  The evidence says: GO to 5% of the tickets

  [ OK ] The three gates of the capstone are met. Score the rest with the table in COURSE.md.
```

Do your sentence and the evidence disagree? Then the last line says `gate 3`.

## Step 5.6: check

```bash
python ../check.py 5
```

```text
Module 5
  [ OK ] all files are there
  [ OK ] your pieces: gates.csv, thresholds.csv, rollback-plan.md, stage-2-results.json, recommendation.md

ALL CHECKS PASSED.
```

## Teaching notes

- Hold the go/no-go as a role play, ten minutes. The sceptic may only ask: "How do you know?"
- Give half of the group `data/stage-2-no-go.json`. They have to write the harder recommendation.

## Think

1. Who at your place may switch something off without asking? Do they know it?
2. Which change *outside* your assistant would hurt it most?

**Next:** [finish and compare](./06-finish-and-compare.md)
