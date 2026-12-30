# 07 · Run the finished project

**Time:** 15 minutes · **Goal:** see where you're going, without writing anything.

```bash
cd project
python -m unittest discover -s tests
```

```text
Ran 17 tests

OK
```

Then, in this order:

| Command | Look at |
|---|---|
| `python -m launchpack.value` | the idea with 16 points that is out |
| `python -m launchpack.risk` | seven actions, and not one level for all |
| `python -m launchpack.refund_tool --all` | the word "paid", column by column |
| `python -m launchpack.evalset` | the order of the failures |
| `python -m launchpack.cost` | who is cheaper, and why |
| `python -m launchpack.rollout` | week three |
| `python -m launchpack.report` | criteria next to results |

A longer tour with explanations and pictures is in [WALKTHROUGH.md](../../WALKTHROUGH.md).

## Break it on purpose

Copy the folder first: `cp -r project project-copy`, on Windows `Copy-Item project project-copy -Recurse`. Then, in the copy:

1. In `pack/controls.csv`, change a control to "The prompt tells it not to". Run `python -m launchpack.risk`.
2. In `pack/cost-sheet.json`, set `"chosen": "small"`. Run `python -m launchpack.cost`.
3. In `pack/gates.csv`, write "looks stable" as a gate. Run `python -m launchpack.rollout`.

Each time, one line with `[FIX]` tells you what's wrong. Delete the copy afterwards.
