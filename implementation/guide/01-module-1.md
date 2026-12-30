# 01 · Module 1: use cases and value

**Time:** 30 minutes · **Video:** module 1 (50 minutes) · **Files:** `pack/backlog.csv`, `pack/feature-brief.md`

**Goal:** one idea that survives two hard questions, and a sentence that says what would prove it wrong.

## Before you start

- [ ] [Set-up](./00-setup.md) is done, and you're in `learner-pack`.
- [ ] You've read [chapter 1](../../work-along/01-module-1-use-cases-and-value.md), or watched the video.

## The ideas

- Try a rule first, then a search. AI is for what's left.
- Knock out first, score second.
- A useful hypothesis has two numbers, a date and a reason to stop.
- Measure today, or you'll compare with a wish.

## Step 1.1: measure today

```bash
python -m launchpack.value baseline
```

**Expected:**

```text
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

> 🎓 **Explain it:** the average is 8.5 and the median 6.0. A few tickets take very long: the 20 longest eat a third of all time. If you only knew the average, you'd expect too much from the assistant.

## Step 1.2: score six ideas

Open `pack/backlog.csv`. One line for each idea:

| Column | Write |
|---|---|
| `idea` | a few words |
| `rule_or_search` | yes, if a rule or a search would do it |
| `one_mistake_unbearable` | yes, if a single mistake would be too much |
| `value`, `feasibility`, `cost_of_a_mistake`, `ease_of_checking` | 1 to 5, **5 is always good**. For the cost of a mistake, 5 means harmless |
| `why` | where your scores come from |

```bash
python -m launchpack.value backlog
```

**Expected** with the scores of the grocer:

```text
Backlog: knock out first, score second
  Idea                                     Total  Rank
  ---------------------------------------  -----  ----
  Refund assistant                         17     1
  Answer "When are you open?"              16     out
  Sum up long complaints                   15     2
  Write product descriptions               14     3
  Suggest substitutes                      13     4
  Close accounts for abuse, automatically  9      out
  The decision hangs on value at 2 instead of 5: “Sum up long complaints” takes first place
  The decision hangs on feasibility at 1 instead of 4: “Sum up long complaints” takes first place
  The decision hangs on ease of checking at 2 instead of 5: “Sum up long complaints” takes first place

  [ OK ] The backlog has an order you can defend.
```

> 🎓 **Explain it:** the last lines are the most useful ones. They show which single score carries the decision. Go and check that score with somebody else.

## Step 1.3: write the brief

Open `pack/feature-brief.md` and replace every `[blank]`. Take most time for section 3:

> We believe that **an assistant that drafts refund replies** for **support people** who **answer refund tickets** will change **the median handling time** from **6** to **4 minutes**, and **wrong replies** from **12%** to **6% or less**, by **31 March 2027**. We will stop if, after **four weeks with 25% of the tickets**, **the median is still over 5 minutes or more than 12% are wrong**.

"We don't know yet, we ask the head of support on Monday" is a good entry. An empty section isn't.

## Step 1.4: check

```bash
python ../check.py 1
```

```text
Module 1
  [ OK ] all files are there
  [ OK ] your pieces: backlog.csv, feature-brief.md

ALL CHECKS PASSED.
```

## Teaching notes

- Let two people score the same idea without talking. The difference is the lesson.
- The strongest moment is the idea with 16 points that is out. Ask why before you explain it.
- People write "happier customers". Ask: which number would move?

## Think

1. Which idea of your own company would be knocked out by the first question?
2. What would have to happen for you to stop your favourite project?

**Next:** [module 2](./02-module-2.md)
