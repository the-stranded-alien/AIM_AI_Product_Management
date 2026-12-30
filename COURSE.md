# Course plan

- **Project:** a launch pack for an AI feature, with a go or no-go at the end
- **Audience:** product managers, and people who want to become one. Also designers, analysts and team leads who decide about AI features
- **Recorded time:** 336 minutes (5 hours 36 minutes)
- **Own work:** about 3½ hours of exercises, and 90 minutes for the capstone
- **Learners need:** a spreadsheet, a text editor, and basic percentages. Python 3.10 or newer is useful and not required. No coding, no AI account

## The modules

| Part | Minutes | Learners can show |
|---|---:|---|
| Welcome | 16 | what an AI product manager decides, and what a launch pack is |
| 1. Use-case selection and value hypotheses | 50 | a scored backlog, and a hypothesis that can be proved wrong |
| 2. Copilot vs agent: autonomy and risk | 55 | a level for each action, and a control that works outside the prompt |
| 3. Evaluation sets as executable product requirements | 85 | 30 verdicts, failure groups ranked by harm, and a launch rule |
| 4. Latency, cost, model and UX trade-offs | 60 | the cost of a completed task, and a memo that decides |
| 5. Human fallback, staged rollout and post-launch learning | 50 | gates with numbers, and a rollback that somebody has tried |
| Capstone: the launch pack | 20 | a recommendation that follows from the evidence |

## Welcome (16 minutes)

| Time | Section |
|---|---|
| 0–6 | [W1 What AI product management is](./work-along/00-welcome.md#what-is-ai-product-management) |
| 6–10 | [W2 What you will build](./work-along/00-welcome.md#what-you-will-build) |
| 10–16 | [W3 The refund case](./work-along/00-welcome.md#refund-case) |

## Module 1 (50 minutes)

**The question:** is it worth building, and how will we know?

| Time | Section |
|---|---|
| 0–7 | [1.1 What changes when output varies](./work-along/01-module-1-use-cases-and-value.md#when-output-varies) |
| 7–15 | [1.2 Which problems suit AI](./work-along/01-module-1-use-cases-and-value.md#problems-that-suit-ai) |
| 15–25 | [1.3 Scoring a backlog](./work-along/01-module-1-use-cases-and-value.md#score-a-backlog) |
| 25–32 | [1.4 The value hypothesis](./work-along/01-module-1-use-cases-and-value.md#value-hypothesis) |
| 32–40 | [1.5 Baseline before build](./work-along/01-module-1-use-cases-and-value.md#baseline-before-build) |
| 40–50 | [1.6 The AI feature brief](./work-along/01-module-1-use-cases-and-value.md#ai-feature-brief) |

**Guided build:** score the backlog and write the brief, [guide 1](./implementation/guide/01-module-1.md), about 30 minutes.
**Knowledge check:** why is an idea with 16 of 20 points out, while one with 15 stays in?

## Module 2 (55 minutes)

**The question:** what may it do alone?

| Time | Section |
|---|---|
| 0–6 | [2.1 Assistant, copilot, agent](./work-along/02-module-2-autonomy-and-risk.md#assistant-copilot-agent) |
| 6–14 | [2.2 Five autonomy levels](./work-along/02-module-2-autonomy-and-risk.md#five-autonomy-levels) |
| 14–23 | [2.3 Autonomy for each action, not for the product](./work-along/02-module-2-autonomy-and-risk.md#autonomy-per-action) |
| 23–31 | [2.4 Sizing the risk of an action](./work-along/02-module-2-autonomy-and-risk.md#size-the-risk) |
| 31–39 | [2.5 How agents fail](./work-along/02-module-2-autonomy-and-risk.md#how-agents-fail) |
| 39–47 | [2.6 A malicious ticket](./work-along/02-module-2-autonomy-and-risk.md#a-malicious-ticket) |
| 47–55 | [2.7 From risk to acceptance test](./work-along/02-module-2-autonomy-and-risk.md#risk-to-acceptance-test) |

**Guided build:** the action map and the controls, [guide 2](./implementation/guide/02-module-2.md), about 30 minutes.
**Knowledge check:** the prompt says "never refund more than 500 rupees". Why isn't that a control?

## Module 3 (85 minutes)

**The question:** does it work well enough?

| Time | Section |
|---|---|
| 0–7 | [3.1 Turning a requirement into a check](./work-along/03-module-3-evaluation-sets.md#requirement-to-check) |
| 7–15 | [3.2 Two sources of cases](./work-along/03-module-3-evaluation-sets.md#two-sources-of-cases) |
| 15–25 | [3.3 Designing the 30 cases](./work-along/03-module-3-evaluation-sets.md#design-30-cases) |
| 25–35 | [3.4 Reading the outputs](./work-along/03-module-3-evaluation-sets.md#read-the-outputs) |
| 35–44 | [3.5 Building the failure taxonomy](./work-along/03-module-3-evaluation-sets.md#failure-taxonomy) |
| 44–52 | [3.6 Pass or fail](./work-along/03-module-3-evaluation-sets.md#pass-fail-rubrics) |
| 52–60 | [3.7 Three kinds of grader](./work-along/03-module-3-evaluation-sets.md#three-graders) |
| 60–69 | [3.8 Can you trust the judge?](./work-along/03-module-3-evaluation-sets.md#trust-the-judge) |
| 69–77 | [3.9 What 30 cases can tell you](./work-along/03-module-3-evaluation-sets.md#what-30-cases-tell-you) |
| 77–85 | [3.10 From score to launch criterion](./work-along/03-module-3-evaluation-sets.md#score-to-launch-criterion) |

**Guided build:** 30 verdicts, groups, rubrics and the criterion, [guide 3](./implementation/guide/03-module-3.md), about 75 minutes.
**Knowledge check:** a version passes 30 of 30. What may you say in the launch meeting, and what not?

## Module 4 (60 minutes)

**The question:** what does a finished task cost, and which model do we take?

| Time | Section |
|---|---|
| 0–7 | [4.1 Where the time goes](./work-along/04-module-4-latency-cost-and-model.md#where-time-goes) |
| 7–15 | [4.2 Where the money goes](./work-along/04-module-4-latency-cost-and-model.md#where-money-goes) |
| 15–25 | [4.3 The cost of a completed task](./work-along/04-module-4-latency-cost-and-model.md#cost-per-completed-task) |
| 25–35 | [4.4 Choosing a model with your own cases](./work-along/04-module-4-latency-cost-and-model.md#choose-a-model) |
| 35–42 | [4.5 Before you take a bigger model](./work-along/04-module-4-latency-cost-and-model.md#before-a-bigger-model) |
| 42–51 | [4.6 Designing for uncertain output](./work-along/04-module-4-latency-cost-and-model.md#design-for-uncertain-output) |
| 51–60 | [4.7 The trade-off memo](./work-along/04-module-4-latency-cost-and-model.md#trade-off-memo) |

**Guided build:** the cost sheet and the memo, [guide 4](./implementation/guide/04-module-4.md), about 40 minutes.
**Knowledge check:** the small model costs a twentieth of the medium one. When is it still the dearer choice?

## Module 5 (50 minutes)

**The question:** can we stop it quickly, and do we learn from it?

| Time | Section |
|---|---|
| 0–8 | [5.1 Fallback to people that works](./work-along/05-module-5-fallback-rollout-learning.md#human-fallback) |
| 8–17 | [5.2 Rollout in stages](./work-along/05-module-5-fallback-rollout-learning.md#rollout-in-stages) |
| 17–23 | [5.3 The rollback plan](./work-along/05-module-5-fallback-rollout-learning.md#rollback-plan) |
| 23–31 | [5.4 The launch dashboard](./work-along/05-module-5-fallback-rollout-learning.md#launch-dashboard) |
| 31–37 | [5.5 Legal questions to ask early](./work-along/05-module-5-fallback-rollout-learning.md#legal-questions-early) |
| 37–43 | [5.6 Learning after the launch](./work-along/05-module-5-fallback-rollout-learning.md#learning-after-launch) |
| 43–50 | [5.7 The go/no-go meeting](./work-along/05-module-5-fallback-rollout-learning.md#go-no-go) |

**Guided build:** gates, thresholds, rollback and recommendation, [guide 5](./implementation/guide/05-module-5.md), about 30 minutes.
**Knowledge check:** in week three, quality falls to 86%. Who does what, and how long may it take?

## Capstone (20 minutes, plus 90 minutes of your own)

| Time | Section |
|---|---|
| 0–8 | [C1 Your launch pack](./work-along/06-capstone.md#capstone) |
| 8–20 | [C2 A pack that passes and one that doesn't](./work-along/06-capstone.md#capstone-samples) |

## How the work is scored

100 points, 70 to pass.

| Criterion | Points | Passes | Doesn't pass |
|---|---:|---|---|
| Feature brief and value hypothesis | 15 | baseline, target, date and stop condition are numbers | the value is a feeling |
| Autonomy and risk map | 15 | every action has a level, a control and a test | one level for the whole product |
| 30-case set | 25 | common, edge, refusal and hostile cases, each with the expected behaviour | near copies, or no expected result |
| Taxonomy and rubrics | 15 | categories come from reading, with examples for pass and fail | "bad answer" |
| Cost of a task | 10 | includes checking and failures, assumptions are visible | only token prices |
| Launch criteria, dashboard, rollback | 10 | number, threshold, window and owner for each gate | no trigger or no owner |
| Recommendation | 10 | follows from the evidence and names its limits | ignores a criterion that failed |

**Three gates that no points can replace:**

1. All 30 cases have an expected behaviour and a reason.
2. Every action that can't be undone needs an approval, or is out of scope.
3. The recommendation agrees with the pack's own criteria.

`python -m launchpack.report` checks these three gates. The points come from a person. A well-argued **no-go can have full marks**.

**Hand in** the folder `pack/` and the output of the report. Leave out anything with real customer data.

**If you want to go further,** choose one: extend the set to 60 cases and see how the range changes; let a model as judge read the outputs and report how well it agrees with you; or run the set on a second model and write the memo again.
