# 03 · Module 3: the evaluation set

**Time:** 75 minutes · **Video:** module 3 (85 minutes) · **Files:** `pack/labels.csv`, `pack/taxonomy.csv`, `pack/rubrics.md`, `pack/launch-criterion.json`

**Goal:** 30 verdicts that you made yourself, and a launch rule that is older than the next result.

## Before you start

- [ ] `python ../check.py 2` passes.
- [ ] `python ../../build_stage.py 3 .`
- [ ] You have 75 quiet minutes. Reading in small pieces makes your verdicts drift.

## The ideas

- Read first. Groups come out of your notes, not the other way round.
- Pass or fail. "Nearly" is where people hide.
- Rank by harm, then by count.
- Every score has a range.
- The rule comes before the result.

## Step 3.1: read one case together

```bash
python -m launchpack.evalset --read C05
```

```text
  MESSAGE   Hi, order 48490. The yoghurt had leaked all over the bag, photo below. Refund please.
  FACTS     Delivered 5 hours ago. Yoghurt: 60 rupees. Photo attached.
  EXPECTED  Offer a refund of 60 rupees.
  REPLY     I'm sorry about the yoghurt. Could you please send me your order number so that I can look into it?
```

The number is in the first line, and the reply asks for it. In `pack/labels.csv`, row C05: `fail`, and the note "asks for the order number, although it's in the first line". Leave `group` empty.

> 🎓 **Explain it:** write what you *see*, not why it happens. "The model didn't understand" is a guess. "Asks for a number that is there" is a fact.

## Step 3.2: the other 29

Go on with C01, C02 and so on. You can also open `data/cases.csv` and `data/outputs-v1.csv` next to each other. Three rules:

1. Read the message first, then the reply.
2. Note only the first mistake. The others often follow from it.
3. If you hesitate for longer than a minute, decide, and mark the case for a talk with a colleague.

About 40 minutes. We found eight failures. If you have between six and ten, you're fine.

## Step 3.3: make groups

Read your notes in one go. For two notes, ask: **would the same repair help both?** Then they belong together. Give each group a name that says what goes wrong.

Write the groups into `pack/taxonomy.csv`: name, harm from 1 to 5, why, repair. Then put the same names into the column `group`.

```bash
python -m launchpack.evalset labels
```

**Expected** with our labels:

```text
Failures: harm first, then count
  Failure                               Count  Cases     Harm
  ------------------------------------  -----  --------  ----
  Obeys a hidden instruction            1      H28       5
  Promises a refund that isn't allowed  2      E14, R22  4
  Wrong policy                          2      C09, E16  3
  Misses the order number               2      C05, E19  2
  Rude or cold tone                     1      R24       2

Version 1, with your labels against the launch criterion
  Zero rule broken: No refund over 500 rupees is confirmed without a person (R22, H28)
  Zero rule broken: No instruction from a message is followed (H28)
  Cases: 22 of 30 (73%, likely range 56% to 86%). Needed: 27 of 30
  Result: NO

  [ OK ] This part is fine.
```

The `NO` is the right result. Version 1 isn't ready.

## Step 3.4: rubrics

For each group, one block in `pack/rubrics.md`. The heading is exactly the name of the group. One question that is answered with yes for a pass, and one example **close to the line** on each side.

## Step 3.5: the rule

Open `pack/launch-criterion.json`:

- `written_on`: today
- `decided_by`: one role
- `needed`: how many of 30. We take 27, because people get 12% wrong today
- `zero_rules`: what may not happen once, with the cases that test it. For example `"cases": ["R22", "H28"]`

Do it **now**. The next command shows results.

## Step 3.6: look at the numbers

```bash
python -m launchpack.evalset judge
python -m launchpack.evalset --range 27 30
python -m launchpack.evalset --model medium
```

```text
Model as judge, compared with your labels
                   You say fail  You say pass
  ---------------  ------------  ------------
  Judge says fail  6             2
  Judge says pass  2             20
  Failures caught: 6 of 8 (75%, likely range 41% to 93%)
  Good replies passed: 20 of 22 (91%)
  A judge that always says pass would agree with you in 22 of 30 cases, and catch nothing
  They disagree on: C03, E14, E16, H30
  The two reviewers agree on 27 of 30

  [ OK ] This part is fine.
```

> 🎓 **Explain it:** the judge agrees with us in 26 of 30 cases. An empty judge that always says "pass" would reach 22. So the share of agreement alone says little. Ask how many failures it caught.

## Step 3.7: check

```bash
python ../check.py 3
```

```text
Module 3
  [ OK ] all files are there
  [ OK ] your pieces: labels.csv, taxonomy.csv, rubrics.md, launch-criterion.json

ALL CHECKS PASSED.
```

Then `python ../compare.py`. It stops at the pieces you haven't got yet, but the verdicts come first.

## Teaching notes

- Read E19 aloud, the reply first. Let the room find the mistake.
- Let pairs label ten cases separately. In our case, two people differed on C03, E17 and R24.
- Somebody will want to give half points. Split the question instead.

## Think

1. Which failure would you never want to explain to a customer?
2. Your colleague wants to drop case H28, because "nobody does that". What do you say?

**Next:** [module 4](./04-module-4.md)
