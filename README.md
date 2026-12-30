# AI Product Management: from idea to launch pack

This course answers one question: should this AI feature go live? You take one invented case, an assistant that drafts refund replies for an online grocer, and build the folder that lets somebody else decide: a brief, a map of what the assistant may do alone, 30 test cases with verdicts, the cost of a finished task, a plan to launch in stages, and a one-page recommendation.

**You don't write any code.** You write short texts and fill in tables. A small tool that comes with the course does the arithmetic and tells you what is missing. If you don't want to use a terminal at all, every module also works with the Excel and Word files in `project/templates/`.

**New to AI products? Read [AI-PRODUCT-THEORY.md](./AI-PRODUCT-THEORY.md) first.** It explains every idea in plain words and goes with a theory deck.

**Ready to build? Start with [implementation/README.md](./implementation/README.md).**

## The chapters

| Chapter | What you make |
|---|---|
| [Welcome](./work-along/00-welcome.md) | nothing yet: the job, the pack and the case |
| [Module 1](./work-along/01-module-1-use-cases-and-value.md) | a scored backlog and a feature brief |
| [Module 2](./work-along/02-module-2-autonomy-and-risk.md) | a map of actions, and a control with a test for each risk |
| [Module 3](./work-along/03-module-3-evaluation-sets.md) | verdicts on 30 cases, failure groups, rubrics, a launch criterion |
| [Module 4](./work-along/04-module-4-latency-cost-and-model.md) | a cost sheet and a one-page memo |
| [Module 5](./work-along/05-module-5-fallback-rollout-learning.md) | gates, thresholds, a rollback plan and your recommendation |
| [Capstone](./work-along/06-capstone.md) | the finished pack, scored |

## The other documents

- [COURSE.md](./COURSE.md): timetable, what learners can do afterwards, and how the work is scored
- [PROJECT-BRIEF.md](./PROJECT-BRIEF.md): the problem, in one page
- [HLD.md](./HLD.md) and [LLD.md](./LLD.md): how the pack fits together, and what is in each file
- [BUILD.md](./BUILD.md): the build in short. [STEP-BY-STEP.md](./STEP-BY-STEP.md): the same as a list to tick off
- [WALKTHROUGH.md](./WALKTHROUGH.md): one tour through the finished pack, with pictures
- [PROJECT-EXPLAINED.md](./PROJECT-EXPLAINED.md): every file, and why it is there
- For teachers: [VIDEO-SCRIPT.md](./VIDEO-SCRIPT.md) (eight short videos), [RECORDING-SCRIPT-5H36.md](./RECORDING-SCRIPT-5H36.md) (the whole course), [RECORDING-SCRIPT-RUN-PROJECT.md](./RECORDING-SCRIPT-RUN-PROJECT.md) (the finished pack, live), the [teaching deck](./AI-Product-Management-Teaching-Deck.pptx) and the [theory deck](./AI-Product-Management-Theory-Deck.pptx)
- [evidence/VERIFICATION.md](./evidence/VERIFICATION.md): what was tested, and what wasn't
- [docs/WHAT-AGES.md](./docs/WHAT-AGES.md): prices, laws and names to check again

## Run the finished pack

You need Python 3.10 or newer, and nothing else. No account, no key, no internet.

```bash
cd project
python -m launchpack.report
```

On macOS, type `python3` instead of `python`.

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

## Good to know

Everything in the case is invented: the grocer, the customers, the 200 tickets, the replies and all the results. The replies of the assistant and the results of the three models were **written for this course**. No model was run. The prices are real list prices, read on 29 December 2026.
