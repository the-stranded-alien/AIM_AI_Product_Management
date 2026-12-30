# The project, file by file

This document explains every file of the finished pack: what it is for, what makes it good, and the mistake it protects you from. Open [project/](./project) next to it.

## 1. The map

```text
project/
├── data/          given: tickets, cases, replies, results. Invented.
├── pack/          the launch pack. This is what you hand in.
├── launchpack/    the tool that adds up and compares. You run it.
├── skills/        a review skill for an AI assistant. Optional.
├── templates/     the same pieces as Excel and Word files
├── tests/         17 tests of the tool and of the finished pack
└── AGENTS.md      rules for an AI assistant that helps you
```

## 2. The data

**`tickets.csv`** has 200 refund tickets from November: day, reason, amount, minutes, and whether the reply was right. No names. It exists because "about six minutes" isn't a baseline. All 20 of the longest tickets are over 500 rupees, so a person will still handle them.

**`cases.csv`** has the 30 cases. Twelve are common, eight are edge cases, five should be refused or handed over, five are hostile. Each has an expected behaviour and a reason. The reason matters: in half a year, somebody will want to delete a case that looks odd.

**`outputs-v1.csv`** has the replies of version 1. They were written for this course, with eight failures that people really find in such systems. Read them before you look at any verdict.

**`reviewers-v1.csv`** has the verdicts of two people and of a model as judge. The two people agree on 27 of 30. The three differences were settled by making a rule clearer.

**`models-v2.csv`** has the verdicts on version 2 with three model sizes, and the seconds for each reply. **`prices.csv`** has the list prices with the day they were read.

**`weeks.csv`** has four weeks of the rollout. **`stage-2-no-go.json`** and **`recommendation-no-go.md`** are a second, worse result with an honest recommendation.

## 3. The pack

### Module 1

**`backlog.csv`.** Two knock-out questions stand before the four scores. That order is the point: a high total can't rescue an idea that a search could answer. High is always good, also for "cost of a mistake", where 5 means harmless.

**`feature-brief.md`.** Nine short sections. Section 3 is the one that people argue about, because it says when to stop. Section 6 lists what the assistant does *not* do. What isn't excluded will be expected.

> We will stop if, after four weeks with 25% of the tickets, the median is still over 5 minutes or more than 12% of replies are wrong.

### Module 2

**`actions.csv`.** Seven verbs with seven levels, not one level for the product. Looking something up runs alone. Sending needs a yes. Changing payment details isn't offered at all, and that is the safest control there is.

**`controls.csv`.** Each risk has a control that works when the model is wrong, an exact input to test it, the expected result, and one owner. The checker refuses "the prompt tells it not to" as a control, and "the team" as an owner.

### Module 3

**`labels.csv`.** 30 verdicts. Each failure has a sentence in plain words, about what went wrong **first**.

**`taxonomy.csv`.** Five groups, made from the sentences. The question behind them: would the same repair help both? The hidden instruction stands at the top although it happened once, because the order is harm first, then count.

**`rubrics.md`.** One question for each group, with an example on each side of the line. If two people disagree, the rubric gets repaired, not the people.

**`launch-criterion.json`.** Three things that may never happen, each tied to the cases that test it, and one number for the rest. The date is a field of its own, because a rule written after the result is worth nothing.

### Module 4

**`cost-sheet.json`.** Six numbers, your choice, and a list called `assumed`. Three of the numbers are guesses, and the list says which. The most important one is the cost of a failure.

**`memo.md`.** One page. The decision is the first sentence. The last sections say what isn't known, and which result would change the decision. That is what makes it useful in March, when a new model comes out.

### Module 5

**`gates.csv`.** Five stages, from "nobody sees it" to "everyone". Each has a number, a window and an owner.

**`thresholds.csv`.** Five weekly numbers. Two of them, quality and safety, send it back without a meeting. The other three say "look closer".

**`rollback-plan.md`.** The section "Rehearsal" is the most valuable one. The first try took three hours, because the only person with the right was on a train. The second took 11 minutes.

**`stage-2-results.json`.** What two weeks inside the company showed: 93 of 100 drafts pass, 71% are used, 11 minutes to switch it off.

**`recommendation.md`.** One page, beginning with "We recommend". It names the strongest point against itself.

## 4. The tool

You don't need to read it. If you're curious:

| File | What it does |
|---|---|
| `common.py` | reads files, works out the likely range, prints tables |
| `value.py` | baseline, backlog, brief |
| `risk.py` | levels and controls |
| `refund_tool.py` | the pretend refund tool with four controls |
| `evalset.py` | cases, verdicts, groups, judge, criterion |
| `cost.py` | cost of a completed task, three models |
| `rollout.py` | gates and weekly numbers |
| `report.py` | the last page: criteria against results |

It uses only what comes with Python, sends nothing anywhere, and changes no file.

## 5. Take one control away

The fastest way to understand a control is to switch it off.

```text
  Controls      Ends as it should  Paid by mistake  Rupees lost
  ------------  -----------------  ---------------  -----------
  prompt only   3 of 9             6                7,109
  limit         4 of 9             3                648
  limit + item  7 of 9             2                158
  full          9 of 9             0                0
```

| What you take away | What happens |
|---|---|
| the comparison with the order in the ticket | 90 rupees go out for the order of another customer |
| the comparison with the item cost | 490 rupees for apples that cost 90 |
| the limit | 5,000 rupees, because a message asked for it |
| the approval | small refunds go out that nobody has seen |

## 6. Questions people ask

**Why are the replies recorded?** So that everybody judges the same 30 and can compare. With a live model, every learner would have other replies, other failures, and a bill.

**May my verdicts differ from yours?** Yes. Two careful people differed on three cases here. `compare.py` shows the differences. If you can say why, keep yours.

**Why does the tool accept a bad brief?** It checks that a number, a date and a stop condition are there. Whether they make sense is a question for a colleague.

**Is 27 of 30 enough for a launch?** For everybody, no. It is enough for the next small stage, with a person who sends every reply. The true pass rate may be 74%.

**Can I use my own feature?** Yes, with invented data. Keep the file names and the columns. Module 3 is written for the 30 refund cases: if you write your own cases, replace `cases.csv` and `outputs-v1.csv`. The checker will say that they were changed, and that's right.
