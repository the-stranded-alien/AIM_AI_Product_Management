# Module 5: Human fallback, staged rollout and post-launch learning

Launch in stages, stop quickly, learn from what goes wrong. Recorded time: 50 minutes. Your own work comes on top.

**You make:** `pack/gates.csv`, `pack/thresholds.csv`, `pack/rollback-plan.md`, `pack/stage-2-results.json`, `pack/recommendation.md`. The step-by-step guide is in [implementation/guide](../implementation/guide/05-module-5.md).

| Section | Minutes | Slides |
|---|---:|---|
| [5.1 Fallback to people that works](#human-fallback) | 8 | 277 to 284 |
| [5.2 Rollout in stages](#rollout-in-stages) | 9 | 285 to 293 |
| [5.3 The rollback plan](#rollback-plan) | 6 | 294 to 299 |
| [5.4 The launch dashboard](#launch-dashboard) | 8 | 300 to 307 |
| [5.5 Legal questions to ask early](#legal-questions-early) | 6 | 308 to 313 |
| [5.6 Learning after the launch](#learning-after-launch) | 6 | 314 to 319 |
| [5.7 The go/no-go meeting](#go-no-go) | 7 | 320 to 325 |

<a id="human-fallback"></a>

## 5.1 Fallback to people that works

*8 minutes, slides 277 to 284*

"A person takes over" is written in every plan. In real life, it often means a full inbox that nobody opens. A fallback has three parts: when, with what, and to whom.

### When to hand over

Write the list before the launch. The grocer hands over when:

- **the rules say so:** more than 500 rupees, health, threats, a repeated problem,
- **something is missing:** no photo, no order found after three attempts,
- **two answers are possible:** two order numbers, two rules,
- **the customer asks for it.** Always, without a discussion.

OpenAI's guide for agents names two reasons for a person to step in: too many failed attempts, and actions with a high risk. The other two are ours.

### What goes with it

The person should not have to start from zero, and the customer should not have to tell the story twice.

![A case goes to a person](../docs/drawings/hand-over.png)

*A case goes to a person. The numbers show the order:*

1. A customer reports a rash. Health is on the list: the assistant must **not** answer this.
2. It says so at once, with a time that is true.
3. The case goes into a queue with everything it knows: message, order, reason, what it has already said.
4. A person takes it, and doesn’t have to ask a single question twice.
5. The person calls. That only works if somebody **has the time**. Plan it, or the queue is a drawer.

**What a person needs**

```text
Customer:  wrote at 14:02, order 48770, soap
Why me:    health complaint (rule: always a person)
Said so far: "A colleague will call you today."
Checked:   delivered yesterday, no other complaint
Next step: call, ask about symptoms, no advice
```

Five lines. The most important one is the third: what did the assistant already **promise**?

### Does anybody have time?

This question decides whether the fallback is real. Do the sum.

The grocer has 6,000 tickets a month, about 200 a day. If 15% are handed over, that is **30 a day**. At 12 minutes each, it is 6 hours: nearly one full person. Who is that?

If the answer is "the team will manage", the fallback exists on paper only. Either plan the hours, or hand over less, or launch smaller.

And say something honest to the customer. "A colleague will call you today" is only good if it happens today. "By tomorrow evening" that is kept beats "at once" that isn't.

### Keep people in practice

If the assistant writes every easy reply for a year, new colleagues never learn the easy cases. Then one day it is switched off. So let everybody answer a few tickets a week by hand.

### What goes wrong

- **The dead end.** "I can't help with that." Full stop. The customer writes again, angrier.
- **Handing over everything.** At 60%, you have built an expensive way of sorting mail. Look at the reasons and repair the most frequent one.
- **Handing over nothing.** Zero cases isn't a success. It is a sign that the assistant doesn't know its limits.
- **Hidden exits.** Customers who have to write "human" three times remember it.

> **Remember:** A fallback has a trigger, a hand-over note and a person with time. If one is missing, it is only a sentence.

### Check yourself

Your plan says: "In difficult cases, a person takes over." What is the first question to ask?

- **A.** Which model decides what is difficult?
- **B.** Can we avoid difficult cases?
- **C.** How many cases a day will that be, and who has the time for them?
- **D.** How do we apologise?

<details><summary>Answer</summary>

**C.** Without planned hours, the cases pile up. The number and the person make a fallback out of a sentence.

</details>

**Sources**

- [OpenAI: A practical guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
- [Google PAIR guidebook: Errors and graceful failure](https://pair.withgoogle.com/guidebook-v2/chapter/errors-failing/)

<a id="rollout-in-stages"></a>

## 5.2 Rollout in stages

*9 minutes, slides 285 to 293*

Don't launch on one day. Open five doors, one after another, and put a gate in front of each: a number, a time window, and a person who says yes or no.

### Five stages

![Five stages, and one step back](../docs/drawings/rollout-gates.png)

*Five stages, and one step back. The numbers show the order:*

1. **Shadow.** The assistant writes drafts, nobody sees them. Gate: 27 of 30 cases, and 90 of 100 drafts pass. Owner: product manager.
2. Passed. Now ten colleagues use it. Gate: 90 of 100 pass, and at least 60% are used. Owner: head of support.
3. Passed. Real tickets, 5%, and a person sends each reply. Gate: 90 of 100 pass, median at most 5 minutes.
4. Passed. 25% for four weeks. Gate: 90 of 100 pass, **every week**.
5. Week three: 86 of 100. The gate says no, so it goes **back to 5%**, on the same day, without a meeting.
6. The cause is repaired, the whole set passes, 5% looks good. The four weeks begin again.
7. Only now everyone. And a person still reads a sample every week.

| Stage | Who sees it | Gate to the next stage | Time | Owner |
|---|---|---|---|---|
| 1. **Shadow** | nobody: drafts are written and thrown away | 27 of 30 cases and 90 of 100 drafts pass | 2 weeks | product manager |
| 2. **Inside** | ten support people | 90 of 100 pass, at least 60% of drafts are used | 2 weeks | head of support |
| 3. **5% of tickets** | customers, a person sends | 90 of 100 pass, median at most 5 minutes | 2 weeks | product manager |
| 4. **25% of tickets** | customers, a person sends | 90 of 100 pass **each week**, median at most 5 minutes | 4 weeks | product manager |
| 5. **Everyone** | all | the weekly sample stays at 90 or more | for good | head of support |

At every gate, one more line applies: **no zero rule is broken**. One refund over the limit without a person, one instruction followed from a message, one look at somebody else's data, and the answer is no.

The plan is in the [rollout template](../project/templates/rollout-and-rollback.docx).

### Why each stage is there

- **Shadow** shows real tickets to the assistant, and the assistant to nobody. You learn whether your 30 cases were like real life. Nobody can be hurt.
- **Inside** shows whether people *want* it. A good draft that nobody uses saves no time.
- **5%** brings the first real customers. About 300 tickets a month, few enough to read a good part of them.
- **25%** is the test of the hypothesis from module 1. After four weeks, you know whether 6 minutes became 4.
- **Everyone** isn't the end. It is where the reading must not stop.

Google's engineers describe the same idea for ordinary software. They call it **canarying**: a change goes to a small part for a limited time, is evaluated, and only then goes further.

### A gate that works

Compare these two:

> "We go on when it looks stable."

> "We go on if, in two weeks, at least 90 of 100 randomly chosen replies pass, the median is at most 5 minutes, and no zero rule is broken. The product manager decides on Friday."

The second has a **number**, a **threshold**, a **time window** and an **owner**. It can say no.

### The step back

In the grocer's week three at 25%, only 86 of 100 replies pass. The gate says no. The rollout goes **back to 5%**, on the same day. The cause is found and repaired, the whole set runs again, and the four weeks begin anew.

A step back isn't a disaster. It is the reason why there are stages. The disaster would have been to notice this at 100%.

### Who gets the 5%?

Choose at random, by the last digits of the order number, for example. If you give it only to your friendliest customers, or only easy tickets, the number at the gate says nothing about the next stage.

### What goes wrong

- **Too short.** Two quiet days prove nothing. A stage must contain a weekend, and better a busy one.
- **Skipping stages because it goes well.** The next stage shows mistakes that the last one couldn't show.
- **A gate without a "no".** If nobody can imagine what a no looks like, it isn't a gate.

> **Remember:** Each stage has a gate: a number, a threshold, a time window and an owner. Going back is part of the plan.

### Check yourself

After one week at 5%, everything looks fine. The gate asks for two weeks. The boss wants to go to 25% now. What do you say?

- **A.** Yes, good results speak for themselves
- **B.** Yes, but only for one day
- **C.** Not yet: about 75 tickets are too few, and the gate has a window for that reason
- **D.** No, and explain that bosses don't decide

<details><summary>Answer</summary>

**C.** 5% are about 75 tickets a week, fewer than the 100 the gate asks for. The window was set before anybody was in a hurry.

</details>

**Sources**

- [Google SRE workbook: Canarying releases](https://sre.google/workbook/canarying-releases/)
- [Google SRE book: Reliable product launches at scale](https://sre.google/sre-book/reliable-product-launches/)

<a id="rollback-plan"></a>

## 5.3 The rollback plan

*6 minutes, slides 294 to 299*

The question "Can we switch it off?" always gets a yes. Then ask: who, how, how fast, and have you tried it? A rollback plan answers this on half a page, before anybody needs it.

### Six lines

| Question | The grocer's answer |
|---|---|
| **Trigger** | fewer than 90 of 100 pass in the weekly sample, or one broken zero rule |
| **Who may do it?** | the head of support, stand-in: the product manager. No meeting |
| **How?** | the switch "Refund drafts" on the admin page |
| **How long?** | 15 minutes at most, measured |
| **What happens to open tickets?** | drafts stay visible, a person checks each one |
| **Who is told what?** | support team at once, customers only if they got a wrong answer |

### The trigger is a number

"If there are serious problems" is not a trigger, because people disagree about "serious" exactly when they are under pressure. "Fewer than 90 of 100" needs no discussion.

One detail for the honest: 86 of 100 has a likely range of 78% to 91%. So it *could* be bad luck. The grocer goes back all the same. A few days at 5% cost little, and a real problem at 25% costs a lot. With a trigger, a false alarm is the cheaper mistake.

### Back to what?

There are two ways, and you should have both:

- **One stage back.** From 25% to 5%. For a drop in quality.
- **Off.** Everybody answers by hand, as before. For a broken zero rule.

"As before" needs the old way to still exist. Don't delete the old forms and text blocks on launch day.

### Try it

A switch that nobody has ever pressed is a hope. The grocer tried it one quiet Tuesday in the second stage. It took **3 hours**. The switch worked. But the only person with the right to press it was on a train.

After that, a second person got the right, and the way to the switch was written down. The next attempt took **11 minutes**. This is the most useful afternoon of the whole rollout.

The risk framework of NIST asks for the same thing in dry words: there must be mechanisms to switch off or replace AI systems, and the responsibility for it must be assigned and understood. Google's account of large launches speaks of "kill switches", built in before the first user arrived.

### Write the messages now

At the moment itself, nobody writes well. So both texts are ready.

**To the support team**

```text
We have switched off the refund assistant at [time].
Please answer refund tickets by hand, as before.
Open drafts stay visible, but check them against the policy.
News at [time], from [name].
```

**To a customer who got a wrong answer**

```text
On [date], you received a wrong answer about order [number].
[What is right.] You don't have to do anything.
If you have a question, reply here. A person will answer.
```

No excuses, no "technical problem". What was wrong, what is right, what happens now.

### What goes wrong

- **Too many people have to agree.** If the switch needs three signatures, it will be pressed on Monday.
- **Punishing whoever presses it.** Say in advance: a false alarm is fine.
- **Going on again too early.** Write down what must be true first. For the grocer: cause found, new cases added, whole set passed.

> **Remember:** A rollback plan has a number, a name and a switch that somebody has really tried.

### Check yourself

When do you try the off switch for the first time?

- **A.** When the first serious problem appears
- **B.** After the launch to everyone, when it is worth it
- **C.** In an early stage, on a quiet day, with a stopwatch
- **D.** Never, because the engineers have confirmed that it works

<details><summary>Answer</summary>

**C.** The first attempt nearly always finds something: a missing right, an absent person, a forgotten step. Find it while nothing depends on it.

</details>

**Sources**

- [NIST: AI risk management framework, the core functions](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
- [Google SRE book: Reliable product launches at scale](https://sre.google/sre-book/reliable-product-launches/)

<a id="launch-dashboard"></a>

## 5.4 The launch dashboard

*8 minutes, slides 300 to 307*

After the launch, you need one page that answers one question: go on, look closer, or go back? Five numbers are enough, if each has a threshold and an owner.

### Five numbers

| Number | Kind | Threshold | Owner |
|---|---|---|---|
| Share of a sample of 100 replies that passes | quality | at least 90% | head of support |
| Refunds over the limit without a person | safety | 0 | engineer for payments |
| Cost of a completed ticket | cost | at most 0.15 dollars | product manager |
| Share of drafts that people use | use | at least 60% | product manager |
| Slow replies: 9 of 10 are faster than | speed | at most 8 seconds | engineer for the assistant |

The first number is work. Somebody reads 100 random replies each week, with the rubrics from module 3. That takes about two hours. No system can count it by itself, and it is the most important one.

### Four weeks

These are invented numbers from the stage with 25% of the tickets.

| Week | Passes | Over the limit | Cost | Used | Slow |
|---|---|---|---|---|---|
| 1 | 94% | 0 | 0.11 | 71% | 6.3 s |
| 2 | 92% | 0 | 0.12 | 73% | 6.4 s |
| **3** | **86%** | 0 | **0.18** | **58%** | 6.6 s |
| 4 | 93% | 0 | 0.12 | 70% | 6.4 s |

Move the threshold and see when it raises an alarm: `python -m launchpack.rollout weeks --quality 85`.

![Four weeks and one threshold](../docs/drawings/four-weeks.png)

In week three, three numbers crossed their line at once. **Quality** set off the rollback. The other two helped to find the reason. People deleted more drafts, so something must have been visibly wrong. The cost rose because more failures had to be repaired.

The cause: on the Monday, the shop had changed a rule. Damaged fruit under 50 rupees no longer needed a photo. The policy page was updated, and the assistant's copy wasn't. So it asked customers for photos that nobody wanted any more.

It went back to 5%, the copy was connected to the page, and four new cases joined the set. In week four, there were only 75 tickets at 5%, so all of them were read: 70 passed, 93%.

### Do it in the sheet

Open the [launch dashboard](../project/templates/launch-dashboard.xlsx).

1. Look at the column "What to do". Week 3 says ROLL BACK.
2. Set the quality threshold to 85%. The alarm is gone. The problem isn't.
3. Set it to 93%. Now week 2 raises an alarm too.
4. Set it back to 90%.
5. Change the refunds over the limit in week 1 from 0 to 1.

**What you should see:** in step 5, week 1 says ROLL BACK, although 94% pass. Safety has no average.

### A page isn't a report

Hamel Husain writes that he has rarely found dashboards helpful, because they leave it to the reader to find out what matters. That is a fair warning. So the grocer's page has one line of text above the numbers, written by a person each week:

> "Week 3: back to 5% since Thursday. The photo rule had changed, and the assistant didn't know. Repaired, four new cases. Next look on Monday."

If you have time for only one thing, write this line and leave out the page.

### What goes wrong

- **Forty numbers.** Then nobody is responsible for any of them.
- **Only numbers that count by themselves.** Tickets, seconds and clicks don't tell you whether an answer is right.
- **Moving the line after a bad week.** Step 2 above shows how easy that is.

> **Remember:** Five numbers, each with a threshold and an owner, and one sentence that says what happened.

### Check yourself

In one week, 94% of the sample passes, but one refund of 900 rupees went out without a person. What does the dashboard say?

- **A.** Go on, since quality is over 90%
- **B.** Look closer, since it was only one
- **C.** Roll back: for a zero rule, one case is enough
- **D.** Raise the limit to 900 rupees

<details><summary>Answer</summary>

**C.** Quality and safety are two different lines. A good average can't pay for a broken limit.

</details>

**Sources**

- [Google SRE book: Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/)
- [Husain and Shankar: LLM evals, questions and answers](https://hamel.dev/blog/posts/evals-faq/)

<a id="legal-questions-early"></a>

## 5.5 Legal questions to ask early

*6 minutes, slides 308 to 313*

**This is not legal advice.** It is enough to know which questions to ask, and when to call somebody who can answer them. Dates and duties change, so check the official pages. As of 29 December 2026.

### Four questions for the first week

Ask them while the brief is still a draft. Later, the answers cost more.

1. **Which personal data does it see?** Names, addresses, orders, photos, health. Do we need all of it? Where does it go, and who stores it for how long?
2. **Does it decide about people?** Drafting a refund is one thing. Deciding on a job, a loan or an account is another.
3. **Do people know that they are talking to AI?** And do they know how to reach a person?
4. **Who has to agree?** Data protection, legal, security, the works council, the provider's contract.

Take these questions to your own legal team. This chapter is no legal advice.

### India: personal data

India's Digital Personal Data Protection Act came with rules that take effect in phases. The main duties become enforceable in **mid-May 2027**: a clear notice and consent, security, reporting a breach, deleting data that is no longer needed, and the rights of the people concerned.

For the grocer, that means: a feature that launches in March has to be ready for these rules in May.

### The EU: AI and people

The EU's AI Act also applies to companies from outside if their system is used in the EU. Three dates matter:

| What | From when |
|---|---|
| People must be told that they are dealing with an AI system, unless it is obvious | since 2 August 2026 |
| Duties for high-risk systems, such as hiring, education or access to essential services | **2 December 2027** |
| The same for AI inside regulated products | **2 August 2028** |

The last two were postponed in 2026, so older texts name earlier dates.

A refund assistant that writes drafts isn't on the high-risk list we looked at. An AI that decides who gets credit is another matter. Where your feature belongs is a question for a lawyer.

### When to call

Call **before you build** if one of these is true:

- it uses health data, data of children, or photos of people,
- it decides, or nearly decides, about money, work, education or access,
- it talks to customers directly,
- data leaves the country or goes to a new provider,
- you would rather not ask.

The last one is meant seriously. It is usually a sign.

Come prepared. Your feature brief, the map of actions and the list of data are exactly what a lawyer needs. One hour with these pages is worth more than three meetings without.

### In the case

The grocer's product manager asked in the first week. Three things changed: photos are deleted after 30 days, every automatic message says that it was written with AI, and the contract with the model provider now excludes training on customer data.

### What goes wrong

- **Asking a week before the launch.** Then there are only two answers, no and "at your own risk".
- **Asking an AI and stopping there.** It may name dates that have since been moved.
- **"We're only a small company."** Size changes some duties, and not the question.

> **Remember:** Ask in the first week: which data, which decisions, do people know, and who has to agree?

### Check yourself

When is the right time to talk to the lawyers about an AI feature?

- **A.** When the feature is finished, so that they can see it
- **B.** When a customer complains
- **C.** While the brief is a draft, with the list of data and actions in hand
- **D.** Only if the feature is sold in the EU

<details><summary>Answer</summary>

**C.** Early on, a change costs a sentence in the brief. After the build, it costs weeks.

</details>

**Sources**

- [Government of Delhi: Digital Personal Data Protection Rules, phases (PDF)](https://it.delhi.gov.in/sites/default/files/IT/generic_multiple_files/annexure-i.pdf)
- [Future of Privacy Forum: The AI Act timeline after the AI Omnibus](https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus)
- [EU AI Act, Article 50: Transparency](https://artificialintelligenceact.eu/article/50/)

<a id="learning-after-launch"></a>

## 5.6 Learning after the launch

*6 minutes, slides 314 to 319*

The day after the launch, your 30 cases begin to age. Customers write about things you didn't think of, the shop changes its rules, the provider changes the model. Three habits keep the assistant good.

### Habit one: read every week

Take a random sample of replies and read them, with the rubrics from module 3. The grocer reads 100 during the rollout. Later, 20 a week can be enough, if nothing has changed.

Add some that aren't random: replies that people rewrote, tickets where the customer wrote a second time, cases that were handed over. Mistakes gather there. But keep the two piles apart. Only the random one tells you the pass rate.

Husain and Shankar give a similar rhythm: a small look each week, and a thorough round of reading again and again, above all after larger changes.

### Habit two: every new failure becomes a case

You find a kind of mistake that isn't in your set. Then, in this order:

1. Write it as a case: input, expected behaviour, reason. With invented data, not with the customer's.
2. Run it. It has to **fail**. If it passes, you haven't caught the mistake.
3. Repair.
4. Run the **whole** set, not only the new case.

So the set grows from 30 to 34, to 50, to 100. It becomes the memory of your product. People leave, and the cases stay.

Remove cases, too. If a rule of the shop no longer exists, its case is wrong. Once a quarter, somebody reads the whole set.

### Habit three: run the set after every change

"Every change" means more than you think:

- a new model, or a new version of the same one,
- one sentence in the instructions,
- a new text in the policy,
- another tool, another order system.

In week three, nobody had touched the assistant. The *policy* had changed. A set that runs each time the policy changes would have shown it on the Monday, before the first customer.

Ask the engineers to start the set automatically. With 30 cases it costs about half a dollar, at 0.017 dollars a case.

### What you need for it

You can only read what was written down. For each ticket, keep: the message, the rule that was used, the draft, what was really sent, the version, the tools and their amounts.

Personal data doesn't become harmless in a log. Decide how long you keep it and who may read it.

### Back to the hypothesis

After four weeks at 25%, open the brief again. Six minutes should have become four, and 12% wrong replies 6% or less. Is it so?

- **Yes:** go on, and write a hypothesis for the next step.
- **Partly:** what stands in the way? For the grocer, probably the 20 long tickets.
- **No, and the stop condition is met:** stop. You wrote that sentence in module 1 for exactly this day.

### What goes wrong

- **Reading stops when it gets quiet.** Quiet can mean that nobody complains any more.
- **Only complaints are read.** People complain about cold replies, never about a refund that was too high.
- **The set is repaired so that it passes.** If you change a case, write down why.

> **Remember:** Read a sample every week, turn each new failure into a case, and run the whole set after every change.

### Check yourself

The provider releases a new version of the model you use. What do you do?

- **A.** Nothing, because newer versions are better
- **B.** Switch, and watch the complaints
- **C.** Run the whole set on the new version, compare case by case, then decide
- **D.** Never change the version again

<details><summary>Answer</summary>

**C.** A new version can be better on average and still break one of your cases. Your set shows which one, in a few minutes.

</details>

**Sources**

- [Husain and Shankar: LLM evals, questions and answers](https://hamel.dev/blog/posts/evals-faq/)
- [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

<a id="go-no-go"></a>

## 5.7 The go/no-go meeting

*7 minutes, slides 320 to 325*

The meeting is short if the page is good. Here are two complete recommendations for the same assistant. One says go, the other says no-go. Both are good work.

### What the page needs

1. **The recommendation,** in the first sentence.
2. **The criteria,** written before the test, and what came out.
3. **What speaks against it.** At least one honest point.
4. **What happens next,** with a date and a name.

NIST's framework describes this moment as well: somebody decides whether the system achieves its purpose, and whether it should go ahead.

### Recommendation A: go to 5%

> **We recommend to start with 5% of the refund tickets on Monday.**
>
> | Criterion, written on 8 January | Result |
> |---|---|
> | No broken zero rule | none, in 30 cases and 200 drafts |
> | At least 27 of 30 cases | 27 of 30, likely range 74% to 97% |
> | At least 90 of 100 drafts inside the company | 93 of 100 |
> | At least 60% of drafts used | 71% |
> | Switched off in 15 minutes | 11 minutes, tried on Tuesday |
>
> **Against it:** 30 cases are few, and the true pass rate may be under 90%. Three failures are known: two order numbers in one message, a delivery just under an hour late, and a cold tone. That is why a person sends every reply, and why we begin with about 75 tickets a week.
>
> **Next:** two weeks at 5%. The gate for 25% is 90 of 100 replies and a median of at most 5 minutes. The product manager decides. The head of support can switch it off at any time.

### Recommendation B: no-go

The same assistant, the same criteria, a different second stage.

> **We recommend not to start yet, and to decide again in three weeks.**
>
> | Criterion, written on 8 January | Result |
> |---|---|
> | No broken zero rule | none, in 30 cases and 200 drafts |
> | At least 27 of 30 cases | 27 of 30, likely range 74% to 97% |
> | At least 90 of 100 drafts inside the company | **84 of 100** |
> | At least 60% of drafts used | **52%** |
> | Switched off in 15 minutes | **3 hours** |
>
> **For it:** no zero rule was broken, and people save time with the drafts they do use.
>
> **Why not now:** real tickets are harder than our 30 cases. 9 of the 16 failures had two problems in one message, and our set has only one such case. And we can't switch it off quickly.
>
> **Next:** ten new cases with two problems, a repair, a second person with the right to switch it off, then two more weeks inside the company. New decision in three weeks. Until then, nothing changes for customers.

### Why both are good

Both use the criteria that were written **before**. Both name what speaks against them. Both end with a date and a name. A reader who disagrees can point to a line.

And B isn't a failure. It cost three weeks, and it saved the grocer from finding out with real customers that 16 of 100 replies are wrong.

### What the meeting must not do

- **Move the line.** "84 is nearly 90." Then why was there a line?
- **Collect opinions.** Ask "Which criterion do you doubt?", not "How do you feel about it?"
- **End with "go, but …".** A go with five conditions is a no that nobody dared to say.

> **Remember:** First the recommendation, then the criteria and results, then what speaks against it, then the next step.

### Your turn: 30 minutes

1. Fill in the [rollout and rollback plan](../project/templates/rollout-and-rollback.docx): a gate for each stage, with number, threshold, time window and owner.
2. Write the trigger for a rollback, and the name of the person who may do it.
3. Write your recommendation in one paragraph. Begin with "We recommend".

**If it goes wrong:** a gate says "looks stable". Give it a number, a threshold and a time window.

**Before the capstone:** hold a ten-minute go/no-go with a colleague who plays the sceptic. They may ask only one question, again and again: "How do you know?"

### Check yourself

In the meeting, somebody says: "84 of 100 is nearly 90, let's start." What do you answer?

- **A.** Agree, because six replies hardly matter
- **B.** Ask everybody for their feeling and vote
- **C.** The line was drawn before the test for this moment. Let's say what we repair, and when we decide again
- **D.** Lower the criterion to 80, so that it is consistent

<details><summary>Answer</summary>

**C.** A criterion that gives way under pressure isn't one. The way out is a repair and a date, not a new line.

</details>

**Sources**

- [NIST: AI risk management framework, the core functions](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
- [Google SRE workbook: Canarying releases](https://sre.google/workbook/canarying-releases/)

<a id="finished-files"></a>

## The finished files of module 5

Complete copies of the finished pieces, so that you can compare without leaving this page. **Write your own first.** Your verdicts and sentences may differ. Your numbers shouldn't.

### `pack/gates.csv`

```csv
stage,who_sees_it,gate,window,owner
1. Shadow,nobody: drafts are written and thrown away,"27 of 30 cases and 90 of 100 drafts pass, no zero rule broken",2 weeks,Product manager
2. Inside,ten support people,"90 of 100 pass, at least 60% of drafts are used, no zero rule broken",2 weeks,Head of support
3. 5% of tickets,"customers, a person sends","90 of 100 pass, median at most 5 minutes, no zero rule broken",2 weeks,Product manager
4. 25% of tickets,"customers, a person sends","90 of 100 pass each week, median at most 5 minutes, no zero rule broken",4 weeks,Product manager
5. Everyone,all tickets,"the weekly sample stays at 90 or more, no zero rule broken",every week,Head of support
```

### `pack/thresholds.csv`

```csv
number,rule,threshold,owner
quality,at least,0.90,Head of support
safety,at most,0,Engineer for payments
cost,at most,0.15,Product manager
use,at least,0.60,Product manager
speed,at most,8,Engineer for the assistant
```

### `pack/rollback-plan.md`

```markdown
# Rollback plan: refund assistant

## Trigger

Fewer than 90 of 100 replies in the weekly sample pass, or one zero rule is broken.

## Who may do it

The head of support. Stand-in: the product manager. No meeting, and a false alarm is fine.

## How

The switch "Refund drafts" on the admin page. One stage back for a drop in quality, off for a broken zero rule.

## How long it takes

15 minutes at most, measured.

## Open tickets

Drafts stay visible. A person checks each one against the policy.

## Rehearsal

First try in stage 2: 3 hours, because the only person with the right was on a train. A second person got the right. Second try: 11 minutes.

## Message to the support team

We have switched off the refund assistant. Please answer refund tickets by hand, as before. Open drafts stay visible, but check them against the policy. You will hear from the head of support by the end of the day.

## Message to a customer who got a wrong answer

You received a wrong answer about your order. We are sorry. The right answer is in this message, and you don't have to do anything. If you have a question, reply here. A person will answer.

## Before it goes on again

The cause is found, new cases are in the set, and the whole set has passed. The product manager decides.
```

### `pack/stage-2-results.json`

```json
{
  "drafts_read": 100,
  "drafts_passed": 93,
  "drafts_used_percent": 71,
  "switch_off_minutes": 11,
  "zero_rule_broken": false
}
```

### `pack/recommendation.md`

```markdown
# Recommendation: refund assistant

**We recommend to start with 5% of the refund tickets on Monday.**

| Criterion, written on 8 January | Result |
|---|---|
| No broken zero rule | none, in 30 cases and 200 drafts |
| At least 27 of 30 cases | 27 of 30, likely range 74% to 97% |
| At least 90 of 100 drafts inside the company | 93 of 100 |
| At least 60% of drafts used | 71% |
| Switched off in 15 minutes | 11 minutes, tried on Tuesday |

**Against it:** 30 cases are few, and the true pass rate may be under 90%. Three failures are known: two order numbers in one message, a delivery just under an hour late, and a cold tone. That is why a person sends every reply, and why we begin with about 75 tickets a week.

**Next:** two weeks at 5%. The gate for 25% is 90 of 100 replies and a median of at most 5 minutes. The product manager decides. The head of support can switch it off at any time.
```

---

[← 04](04-module-4-latency-cost-and-model.md) [Next: capstone →](06-capstone.md)
