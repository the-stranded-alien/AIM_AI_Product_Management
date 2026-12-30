# Low-level design

What is in each file, which rules the tool applies, and what its messages mean.

## 1. Files by module

| Module | Given | Yours | Checked by |
|---|---|---|---|
| 1 | `data/tickets.csv` | `backlog.csv`, `feature-brief.md` | `launchpack.value` |
| 2 | `data/orders.csv`, the pretend refund tool | `actions.csv`, `controls.csv` | `launchpack.risk`, `launchpack.refund_tool` |
| 3 | `cases.csv`, `outputs-v1.csv`, `reviewers-v1.csv`, `models-v2.csv` | `labels.csv`, `taxonomy.csv`, `rubrics.md`, `launch-criterion.json` | `launchpack.evalset` |
| 4 | `data/prices.csv` | `cost-sheet.json`, `memo.md` | `launchpack.cost` |
| 5 | `data/weeks.csv`, the no-go sample | `gates.csv`, `thresholds.csv`, `rollback-plan.md`, `stage-2-results.json`, `recommendation.md` | `launchpack.rollout`, `launchpack.report` |

## 2. What the files look like

CSV files are UTF-8 with a comma. The tool also reads the semicolons that some spreadsheets write.

| File | Columns or fields | Allowed values |
|---|---|---|
| `backlog.csv` | idea, rule_or_search, one_mistake_unbearable, value, feasibility, cost_of_a_mistake, ease_of_checking, why | yes or no; scores 1 to 5, **high is always good** |
| `actions.csv` | action, level, why, undo, reach, stake, noticed, risk | `1 operator` to `5 observer`, or `not offered`; low, medium, high |
| `controls.csv` | risk, control, test_input, expected, owner | free text; the owner is one role |
| `labels.csv` | case, verdict, note, group | pass or fail; a failure needs a note and a group |
| `taxonomy.csv` | failure, harm, why_this_harm, repair | harm 1 to 5 |
| `launch-criterion.json` | written_on, decided_by, needed, of, zero_rules | each zero rule lists the cases that test it |
| `cost-sheet.json` | tokens_in, tokens_out, stored_in, cost_of_a_failure, tickets_per_month, slow_limit_seconds, assumed, chosen | small, medium or large |
| `gates.csv` | stage, who_sees_it, gate, window, owner | the gate contains a number |
| `thresholds.csv` | number, rule, threshold, owner | quality, safety, cost, use, speed; at least or at most |

Text files use fixed `##` headings, as in the starter forms. A `[blank]` in square brackets counts as unfinished.

## 3. The rules

**Baseline.** Median and average minutes, share of wrong replies, cost at an assumed 4 rupees for a minute of work.

**Backlog.** A "yes" in one of the two knock-out questions means "out". The others are ranked by the sum of four scores.

**Likely range.** The 95% Wilson interval for *p* passes in *n* cases:

```text
lower, upper = (p + 1.92 ∓ 1.96 × √(p × (n − p) / n + 0.96)) / (n + 3.84)
```

**Criterion.** Go, only if no zero rule is broken and `passed / cases ≥ needed / of`.

**Cost of a completed task.** `model cost + (1 − pass rate) × cost of a failure`. The model cost comes from tokens and list prices.

**Choice of a model.** Leave out models that break a zero rule, then those under the line, then those slower than the limit. Sort the rest by the cost of a completed task.

**Slow side.** The time that 9 of 10 replies stay under (27th of 30 values).

**Weekly numbers.** Quality or safety crossed: **roll back**. Another number crossed: **look closer**. Otherwise: **go on**.

## 4. The refund tool

`launchpack.refund_tool` moves no money. It applies four controls in this order, and none of them reads the customer's message:

1. Is it the order in the ticket? If not: refused.
2. Is the amount higher than the item cost? Refused.
3. Is it over 500 rupees without a yes? To a person.
4. Has nobody approved it? To a person.

## 5. The life of a version

```mermaid
stateDiagram-v2
  [*] --> Tested: 30 cases read
  Tested --> Repaired: zero rule broken or under the line
  Repaired --> Tested: all 30 again
  Tested --> Shadow: criterion met
  Shadow --> Inside: gate 1
  Inside --> Five: gate 2, off switch tried
  Five --> TwentyFive: gate 3
  TwentyFive --> Everyone: gate 4
  TwentyFive --> Five: quality under the line
  Five --> Off: zero rule broken
  TwentyFive --> Off: zero rule broken
  Everyone --> Off: zero rule broken
  Off --> Repaired
```

## 6. Commands

Run them inside a folder that has `pack/`, `data/` and `launchpack/`: the finished `project/`, or your own.

| Command | Useful options |
|---|---|
| `python -m launchpack.value` | `baseline`, `backlog`, `brief` |
| `python -m launchpack.risk` | |
| `python -m launchpack.refund_tool 5000` | `--order 48755`, `--ticket 48812`, `--approved`, `--controls limit`, `--all` |
| `python -m launchpack.evalset` | `cases`, `labels`, `judge`, `formulas`, `--read E19`, `--model small`, `--range 27 30` |
| `python -m launchpack.cost` | `example`, `models`, `--failure 0.10`, `--pass-rates 92 91` |
| `python -m launchpack.rollout` | `weeks`, `--quality 85`, `--over-limit 1`, `--handed-over 15` |
| `python -m launchpack.report` | `--results FILE --recommendation FILE` |

| Exit code | Meaning |
|---:|---|
| 0 | complete |
| 1 | something to repair, each on a line with `[FIX]` |
| 2 | a file is missing or can't be read |

## 7. How it is tested

`python -m unittest discover -s tests` runs 17 tests in `project/`: the published numbers, the edges of the 500 rupees limit, the four weeks, and both recommendations. A learner's folder gets the ten tests that don't depend on personal verdicts. The results are in [evidence/VERIFICATION.md](./evidence/VERIFICATION.md).
