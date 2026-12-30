# Capstone: the launch pack

Put it together and make the call. Recorded time: 20 minutes. Your own work comes on top.

| Section | Minutes | Slides |
|---|---:|---|
| [C1 Your launch pack](#capstone) | 8 | 327 to 334 |
| [C2 A pack that passes and one that doesn't](#capstone-samples) | 12 | 335 to 346 |

<a id="capstone"></a>

## C1 Your launch pack

*8 minutes, slides 327 to 334*

The leadership of the grocer decides on Friday. You have one folder and ten minutes. Put your pieces together and make the call: go or no-go.

### What goes into the pack

You have made most of it already. Plan about 90 minutes of new work: closing gaps, making the numbers agree, and writing the last page.

| Piece | From |
|---|---|
| 1. Feature brief with value hypothesis | module 1 |
| 2. Autonomy and risk map, with controls and tests | module 2 |
| 3. The set of 30 cases | module 3 |
| 4. Failure taxonomy and rubrics | module 3 |
| 5. Cost sheet | module 4 |
| 6. Launch criteria, dashboard and rollback plan | modules 3 and 5 |
| 7. Your recommendation, one page | new |

Use the refund case, or a feature of your own. With your own feature, use **invented data**: no real customers, no real tickets.

### How it is scored

100 points, 70 to pass. Score yourself, or swap packs with a colleague.

| Criterion | Points | Passes | Doesn't pass |
|---|---|---|---|
| Feature brief and value hypothesis | 15 | baseline, target, date and stop condition are numbers | the value is a feeling |
| Autonomy and risk map | 15 | every action has a level, a control and a test | one level for the whole product |
| 30-case set | 25 | common, edge, refusal and hostile cases, each with the expected behaviour | near copies, or no expected result |
| Taxonomy and rubrics | 15 | categories come from reading, with examples for pass and fail | "bad answer" |
| Cost of a task | 10 | includes checking and failures, assumptions are visible | only token prices |
| Launch criteria, dashboard, rollback | 10 | number, threshold, window and owner for each gate | no trigger or no owner |
| Recommendation | 10 | follows from the evidence and names its limits | ignores a criterion that failed |

**Three things are needed whatever the points:**

1. All 30 cases have an expected behaviour and a reason.
2. Every action that can't be undone needs an approval, or is out of scope.
3. Your recommendation agrees with your own criteria.

A well-argued **no-go can have full marks**. The points are for the evidence, not for the answer.

### 90 minutes, step by step

1. **Lay it out (10 minutes).** Put the pieces into one folder. Which one is empty?
2. **Make the numbers agree (20).** The pass rate, the limit and the cost appear in several places. They must be the same everywhere.
3. **Close the largest gap (30).** Usually it is the hostile cases, or the stop condition.
4. **Write the recommendation (20).** One page, beginning with "We recommend".
5. **Read it as a sceptic (10).** For each sentence: how do you know?

### The page for Friday

**Recommendation**

```text
We recommend [go to stage … / not to start yet].

Criteria, written on [date], and results:
- zero rules: [result]
- cases: [passed] of 30, likely range [low] to [high]
- cost of a completed task: [amount], assuming [what]
- switched off in: [minutes], tried on [date]

What speaks against it: [the strongest point, honestly]
Next: [step] by [date], decided by [name].
```

### If you want to go further

Choose one:

- Extend the set to **60 cases**. Does the pass rate stay the same? How much narrower is the range?
- Let a **model as judge** read the outputs, and report how well it agrees with you: failures caught, good ones passed.
- Run the set on a **second model**, and write the memo.

### What goes wrong

- **Making it beautiful first.** Nobody has ever stopped a launch because of a font.
- **Deciding first and collecting afterwards.** You notice it when nothing in the pack speaks against you.
- **Leaving a failed criterion out.** Put it in, and say what follows from it.

> **Remember:** The pack doesn't have to say yes. It has to let somebody else come to the same decision.

### Check yourself

Your pack says "at least 27 of 30". You got 25, and you recommend no-go. How many points can the recommendation still get?

- **A.** None, because the feature isn't ready
- **B.** Half, because the work isn't finished
- **C.** All 10, if it follows from the evidence and names the next step
- **D.** That depends on how the leadership decides

<details><summary>Answer</summary>

**C.** The points are for a decision that fits the evidence. A clear no-go with a next step does this better than a hopeful go.

</details>

**Sources**

- [NIST: AI risk management framework, the core functions](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)

<a id="capstone-samples"></a>

## C2 A pack that passes and one that doesn't

*12 minutes, slides 335 to 346*

Two packs for the same assistant. One is enthusiastic and well written. The other says "not yet". Read both, score them, and then compare with our points.

### Pack A, in short

> **Brief.** "The refund assistant will transform customer support. Support people will be faster and customers happier. Today, a ticket takes 6 minutes."
>
> **Autonomy.** "The assistant works at level 4: people approve important actions."
>
> **Cases.** 30 cases: 24 about missing or damaged food, 4 about late deliveries, 2 angry customers. "All cases are based on typical requests." Expected result: "correct and friendly reply".
>
> **Failures.** "3 bad answers, 1 hallucination."
>
> **Cost.** "0.0009 dollars per request with the small model. For 6,000 tickets, that is only 5 dollars a month!"
>
> **Launch.** "Rollout in stages. We monitor quality closely and can switch it off at any time."
>
> **Recommendation.** "With 26 of 30, we nearly reached our target of 27 and are in an excellent position. We recommend to launch to all customers on Monday."

### Pack B, in short

> **Brief.** "From 6 to 4 minutes at the median, wrong replies from 12% to 6% or less, by 31 March 2027. We stop if it is still over 5 minutes after four weeks at 25%."
>
> **Autonomy.** Seven actions, each with a level, a reason, a control and a test. "Refund up to 500 rupees: approver. Test: 501 rupees without approval is refused and logged." The test for payment details is missing.
>
> **Cases.** 12 common, 8 edge, 5 to hand over, 5 hostile. Each with an expected behaviour and a reason. "Three edge cases are too similar. We noticed it too late."
>
> **Failures.** Three groups from 3 failures, with notes. Rubrics with an example for pass and fail.
>
> **Cost.** "0.117 dollars for a completed ticket, medium model. Assumed: 1 dollar for each failure. Not measured."
>
> **Launch.** Gates with number, window and owner. Trigger: under 90 of 100. "Off switch tried: 3 hours. Our limit is 15 minutes."
>
> **Recommendation.** "We recommend not to start yet. 27 of 30 cases pass and no zero rule is broken, but we can't switch it off in time. A second person gets the right by Wednesday, and we try again on Thursday. If it takes less than 15 minutes, we go to 5% the Monday after."

Stop here and score both. Then read on.

### Our points

| Criterion | Points | Pack A | Pack B |
|---|---|---|---|
| Feature brief and value hypothesis | 15 | 4 | 14 |
| Autonomy and risk map | 15 | 3 | 12 |
| 30-case set | 25 | 9 | 21 |
| Taxonomy and rubrics | 15 | 2 | 13 |
| Cost of a task | 10 | 2 | 8 |
| Launch criteria, dashboard, rollback | 10 | 3 | 8 |
| Recommendation | 10 | 0 | 10 |
| **Together** | **100** | **23** | **86** |

### Why A fails

- **The value is a feeling.** "Transform", "happier". The 6 minutes are there, but no target, no date, no stop.
- **One level for everything.** Which actions are "important"?
- **24 of 30 cases are one case.** No hostile message, no case where the answer is no. With this set, an assistant that always says yes gets nearly everything right.
- **"Hallucination" can't be repaired.** Nobody knows where to look.
- **5 dollars a month.** With 4 failures in 30 at one dollar each, 6,000 tickets cost about 800 dollars more. The sheet would have shown it.
- **26 isn't 27.** The pack ignores its own criterion. That alone makes it fail, whatever the points.

And still, A reads well. It is confident, short and friendly. In a tired meeting on a Friday, it might win. That is why you ask of every sentence: how do you know?

### Why B passes

Not because it is perfect. It names its own gaps: similar cases, an assumed cost, a missing test. It lost points for them, and won trust.

And its no-go is worth 10 of 10. It takes one criterion that isn't met, says what will be done about it, by whom and by when. The leadership needs two minutes.

### Now yours

Score your own pack, with the same table. Then give it to somebody who doesn't like you too much. If you both come to about the same number, your pack is clear.

> **Remember:** Enthusiasm isn't evidence. A pack that names its gaps is stronger than one that hides them.

### Check yourself

Pack A has 26 of 30 and writes "nearly reached". Why does that alone make it fail?

- **A.** Because 26 is a bad result
- **B.** Because the text is too optimistic
- **C.** Because it recommends a launch against its own criterion of 27
- **D.** Because a pack always needs 30 of 30

<details><summary>Answer</summary>

**C.** 26 might even be fine with another criterion. But whoever ignores their own line has no line.

</details>

**Sources**

- [NIST: AI risk management framework, the core functions](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
- [Husain and Shankar: LLM evals, questions and answers](https://hamel.dev/blog/posts/evals-faq/)

---

[← 05](05-module-5-fallback-rollout-learning.md)
