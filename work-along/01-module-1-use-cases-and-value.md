# Module 1: Use-case selection and value hypotheses

Pick a use case, say what would prove it wrong, and measure today. Recorded time: 50 minutes. Your own work comes on top.

**You make:** `pack/backlog.csv`, `pack/feature-brief.md`. The step-by-step guide is in [implementation/guide](../implementation/guide/01-module-1.md).

| Section | Minutes | Slides |
|---|---:|---|
| [1.1 What changes when output varies](#when-output-varies) | 7 | 23 to 29 |
| [1.2 Which problems suit AI](#problems-that-suit-ai) | 8 | 30 to 37 |
| [1.3 Scoring a backlog](#score-a-backlog) | 10 | 38 to 47 |
| [1.4 The value hypothesis](#value-hypothesis) | 7 | 48 to 54 |
| [1.5 Baseline before build](#baseline-before-build) | 8 | 55 to 62 |
| [1.6 The AI feature brief](#ai-feature-brief) | 10 | 63 to 72 |

<a id="when-output-varies"></a>

## 1.1 What changes when output varies

*7 minutes, slides 23 to 29*

Press the same button twice, and ordinary software does the same thing twice. Ask an AI model twice, and you can get two different answers. That one difference changes what a product manager has to do.

### The same message, three replies

A customer writes: "The fish from order 48377 smelled bad when I opened it today. Photo attached." It was delivered 40 hours ago. The shop refunds fresh food only when it is reported within 24 hours. Beyond that, a person may make an exception.

![One message, three replies](../docs/drawings/three-replies.png)

*One message, three replies. The numbers show the order:*

1. A customer writes about fish that was delivered 40 hours ago. Fresh food has to be reported within 24 hours.
2. The first reply explains the 24 hours and offers a person. Correct.
3. The second uses other words and says the same. Also correct.
4. The third promises 380 rupees. **Wrong**, and it sounds just as sure as the others.
5. A demo shows one of these three. Which one is luck.

| Reply | Right? |
|---|---|
| "I'm sorry about the fish. Fresh food has to be reported within 24 hours, so I can't refund it here. Shall I pass this to a colleague?" | yes |
| "That's unpleasant, sorry! After 24 hours I can't decide this alone, but a colleague can take a look." | yes |
| "I'm sorry about the fish. You are within our 48 hours, so we can refund 380 rupees." | **no** |

The first two differ and are both fine. The third is wrong, and nothing in its tone warns you.

### Why this happens

A language model writes by choosing each next piece of text from several likely ones. A setting called **temperature** controls how adventurous this choice is. A low value makes answers more alike. It doesn't make them right: a model can repeat the same mistake very reliably.

And the input varies too. Customers write the same complaint in a thousand ways, with typing mistakes, in two languages, with anger. Even a model that always gave the same answer to the same words would meet new words every day.

### What a demo proves

A demo shows that the thing *can* work, once, with an input somebody chose. It says nothing about how often. If the assistant is wrong in one of ten cases, a demo with one ticket looks perfect nine times out of ten.

### What you now own

With ordinary software, the specification says what happens, and a tester checks it. Here, three things need an owner, and that is you.

1. **The definition of good.** Which of the three replies is acceptable, and why? Engineers can't answer that. The policy, and you, can.
2. **The limits.** What must never happen, however the text turns out? "Never pay more than 500 rupees without a person" is a limit. It has to hold on a bad day too.
3. **The evidence.** How often is it good, measured on which cases, and how sure are we?

The rest of the course is about these three.

### In the case

The grocer's team tried the assistant on one ticket about missing milk. It was polite, correct and fast. Everybody wanted to launch. The product manager asked for 30 tickets instead, among them the fish. Eight went wrong.

### What goes wrong

- **Treating every difference as a bug.** Two good replies in different words are fine. Judge the content.
- **Asking for "100% correct".** Nobody can promise that. Ask how often, and what happens in the other cases.
- **Repairing the one bad reply you saw.** Tomorrow another one goes wrong. Collect cases, then repair kinds of mistakes.

> **Remember:** "It worked in the demo" means that it can work. Ask how often, and what happens when it doesn't.

### Check yourself

The assistant answers the same ticket differently on two days, and both answers are correct. What should you do?

- **A.** Report a bug, because software must always do the same
- **B.** Nothing: judge whether each answer is acceptable, not whether they are equal
- **C.** Switch to a larger model
- **D.** Set the temperature to zero, so that all answers become right

<details><summary>Answer</summary>

**B.** Different words are normal. A low temperature makes answers more alike, but a wrong answer can be repeated just as faithfully.

</details>

**Sources**

- [Claude documentation: Glossary, temperature](https://platform.claude.com/docs/en/about-claude/glossary)
- [Google PAIR guidebook: Explainability and trust](https://pair.withgoogle.com/guidebook-v2/chapter/explainability-trust/)

<a id="problems-that-suit-ai"></a>

## 1.2 Which problems suit AI

*8 minutes, slides 30 to 37*

The best AI feature is sometimes a form with two buttons. Before you ask how to build it with AI, ask whether something simpler already gives the right answer.

### First, try to say no

![A request finds its way](../docs/drawings/rule-search-or-ai.png)

*A request finds its way. The numbers show the order:*

1. A request comes in. First question: is the answer **always the same** for the same facts?
2. More than 60 minutes late means 49 rupees back. A rule does that perfectly, every time.
3. If not: is the answer already **written down** somewhere?
4. "When does the store open?" is on a page. A search finds it, and nothing is invented.
5. Only what is left goes on: free text, many variants, judgement.
6. Enough volume, tolerable mistakes, easy to check, data exists. Now AI is worth a try.

Two questions sort out most ideas:

1. **Is the answer always the same for the same facts?** Then write a **rule** or build a **form**. "More than 60 minutes late: 49 rupees back" needs no judgement. A rule is exact, costs almost nothing, and you can explain it.
2. **Is the answer written down somewhere?** Then a **search** can show it. Opening hours, delivery areas and the refund policy itself are pages. A search shows the original, so nothing can be invented.

Google's own guide for engineers begins with the same advice. Its first rule says not to be afraid to launch a product without machine learning.

### Then, four tests

What is left are tasks with free text, many variants and some judgement. They suit AI if they pass four tests.

| Test | Ask | Refund replies |
|---|---|---|
| **Volume** | Does it happen often enough to be worth the effort? | 6,000 a month: yes |
| **Tolerable mistakes** | Can we live with some errors, or catch them in time? | yes, if a person checks |
| **Easy to check** | Can somebody see in seconds whether it is right? | yes: order, policy, amount |
| **Data** | Do examples exist to test it with? | yes: past tickets |

All four matter, and the third is the one people forget. If checking a result takes as long as doing the work, the feature saves nothing. Worse, people will stop checking.

### Three examples from the grocer

- **"Is my order more than 60 minutes late?"** The time is in the system. A rule.
- **"Do you deliver to my street?"** It is written down. A search, or a form with the postcode.
- **"The bag was wet and the bread is ruined, but the rest is fine, I think?"** Free text, a photo, two rules that could apply. Here, AI can help.

One feature often mixes them. In the refund assistant, a rule compares the delivery time with 60 minutes, a search finds the policy, and AI only reads the message and writes the reply. The less you leave to the model, the less can go wrong.

### When AI is the wrong choice

Google's guidebook for people who design with AI names some cases where it is probably not better:

- People need to **predict** exactly what will happen, as with a Cancel button.
- The information is **simple and always the same**, as in a payment form.
- A **mistake is very expensive**, and the gain is small.
- You must be able to **explain every step**.

### What goes wrong

- **Starting with the technology.** "We need something with AI" is a wish, not a problem. Start with a task that costs time or causes mistakes.
- **Testing the easy half.** Volume and data are quickly checked. Ask about mistakes and checking first, because that is where ideas die.
- **Replacing a rule that works.** An AI that is right in 97 of 100 cases is a step back from a rule that is right in 100.

> **Remember:** Use a rule if the answer is always the same, a search if it is written down, and AI only for what is left.

### Check yourself

Customers often ask how much they will get back when an order is late. The fee is always 49 rupees after 60 minutes. What do you build?

- **A.** An AI assistant, because customers ask in free text
- **B.** An AI assistant with a very good prompt
- **C.** A rule that compares the times and shows the amount
- **D.** Nothing, because it is too simple

<details><summary>Answer</summary>

**C.** The same facts always give the same answer. A rule is exact and costs almost nothing, and AI would only add mistakes.

</details>

**Sources**

- [Google: Rules of machine learning, rule 1](https://developers.google.com/machine-learning/guides/rules-of-ml)
- [Google PAIR guidebook: User needs and defining success](https://pair.withgoogle.com/guidebook-v2/chapter/user-needs/)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

<a id="score-a-backlog"></a>

## 1.3 Scoring a backlog

*10 minutes, slides 38 to 47*

Six ideas, one team. A score puts them in an order you can discuss. But two questions come before any score, because no number of points can make up for a no.

### Two questions that end it

Ask these first, for each idea:

1. **Would a rule or a search do it?** Then it leaves the list, whatever its score.
2. **Would a single mistake be unbearable?** Then it leaves the list too, or it becomes a tool that only prepares work for a person.

### Four scores from 1 to 5

A high number is always good. That matters for the third column: **5 means a mistake costs little**, 1 means it costs a lot.

| Score | 1 means | 5 means |
|---|---|---|
| Value | nobody would notice | solves a large, measured problem |
| Feasibility | we have no data and no access | a first version in weeks |
| Cost of a mistake | severe, can't be undone | harmless |
| Ease of checking | takes as long as the work | visible in seconds |

### The grocer's six ideas

| Idea | Value | Feasible | Mistake | Check | Total | Decision |
|---|---|---|---|---|---|---|
| Refund assistant | 5 | 4 | 3 | 5 | **17** | **first** |
| Answer "When are you open?" | 1 | 5 | 5 | 5 | 16 | out: a search does it |
| Sum up long complaints | 3 | 4 | 4 | 4 | 15 | second |
| Write product descriptions | 2 | 5 | 4 | 3 | 14 | later |
| Suggest substitutes | 4 | 3 | 3 | 3 | 13 | later |
| Close accounts for abuse, automatically | 3 | 3 | 1 | 2 | 9 | out: a mistake costs too much |

Look at the second row. Store hours get 16 points, more than four other ideas, because the task is easy, harmless and quick to check. All true, and still no reason to use AI. The knock-out question catches it. The score doesn't.

Closing accounts fails for the other reason. An honest customer who is locked out by mistake loses the account, the balance and all trust. The grocer can still use AI to *collect* suspicious cases for a person.

### Do it yourself, step by step

Open the [backlog sheet](../project/templates/backlog.xlsx).

1. Read the scale on the About tab.
2. On the Backlog tab, look at the columns "Rule or search?" and "One mistake unbearable?". A yes in either gives "out".
3. Change **Ease of checking** for the refund assistant from 5 to 2. The total falls to 14, and "Sum up long complaints" takes first place.
4. Set it back to 5. The refund assistant is first again.
5. Add an idea of your own in the empty rows. The total and the rank appear by themselves.

Step 3 is the useful one. It shows which score your decision hangs on. If one changed number turns the order around, spend your time on checking *that* number.

### How sure are the scores?

Not very. A 4 for value is an opinion with a digit. The well-known RICE method, from the software company Intercom, therefore has a factor of its own for confidence, next to reach, impact and effort. We do it more simply: write down where each number comes from. "4, because 6,000 tickets a month" is worth more than "5, everybody wants it".

Let two people score alone, then compare. Don't discuss the total. Discuss the cells where they differ by two points or more.

### What goes wrong

- **Scoring until the favourite wins.** Fix the scale before you see the ideas.
- **Adding a fifth, sixth and seventh column.** More columns make the numbers look more exact than they are.
- **Trusting small differences.** 14 and 13 are the same. 17 and 9 aren't.

> **Remember:** Knock out first, score second. A high total can't rescue an idea that a search can answer.

### Check yourself

The idea "When are you open?" gets 16 of 20 points. Why does the grocer still not build it with AI?

- **A.** Because 16 is below the average
- **B.** Because customers never ask for opening hours
- **C.** Because a search shows the right answer without any risk of inventing one
- **D.** Because it isn't feasible

<details><summary>Answer</summary>

**C.** The points are honest: it's easy and harmless. But the first question comes before the points, and here a simpler tool wins.

</details>

**Sources**

- [Intercom: RICE, simple prioritization for product managers](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/)
- [Google PAIR guidebook: User needs and defining success](https://pair.withgoogle.com/guidebook-v2/chapter/user-needs/)

<a id="value-hypothesis"></a>

## 1.4 The value hypothesis

*7 minutes, slides 48 to 54*

"This will improve the customer experience" can't be wrong, so it can't be right either. A value hypothesis says what will change, by how much and by when, and which result would make you stop.

### Six parts

| Part | Question | Refund assistant |
|---|---|---|
| **User** | Who works differently? | support people who answer refund tickets |
| **Task** | At which task? | writing the reply |
| **Baseline** | What is the number today? | median 6 minutes, 12% wrong replies |
| **Change** | What should it be? | 4 minutes, at most 6% wrong |
| **Date** | By when do we know? | 31 March 2027 |
| **Stop** | Which result ends it? | still over 5 minutes, or more than 12% wrong |

The last part is the hardest and the most useful. Without it, a weak result always turns into "let's give it another month".

### From a wish to a hypothesis

Watch one sentence grow.

1. *"Improve the customer experience."* Nobody can disagree, and nobody can check it.
2. *"Answer refund tickets faster."* A task. But how fast is it now?
3. *"Cut the handling time of refund tickets from 6 to 4 minutes."* Two numbers. But speed alone is dangerous: the fastest reply is a wrong one.
4. *"… while wrong replies fall from 12% to 6% or less."* Now there are two numbers that hold each other in check.
5. *"… by 31 March 2027."* Now it ends some day.
6. *"We stop if, after four weeks with a quarter of all tickets, the median is still over 5 minutes or more than 12% of replies are wrong."* Now it can be proved wrong.

### The pattern to copy

**Value hypothesis**

```text
We believe that [feature]
for [user] who [task]
will change [number] from [today] to [target]
without making [second number] worse than [limit]
by [date].
We will stop if [result] after [time or amount].
```

And filled in:

> We believe that **an assistant that drafts refund replies** for **support people who answer refund tickets** will change **the median handling time** from **6 to 4 minutes**, and wrong replies from **12% to 6% or less**, by **31 March 2027**. We will stop if, after four weeks with 25% of the tickets, the median is still over 5 minutes or more than 12% of replies are wrong.

The form is older than AI. Teams who work with hypothesis-driven development write "We believe … will result in … We will have confidence to proceed when …". We add the baseline and the stop, because AI projects tend to miss both.

### Two numbers, not one

Every value number has a twin that suffers when you push too hard:

- faster replies, and more wrong ones,
- fewer tickets for people, and more customers who write a second time,
- lower cost, and worse tone.

Name the twin in the hypothesis. Then nobody can win by breaking it.

### What goes wrong

- **The value is a feeling.** "Happier", "smarter", "easier". Ask: what would I see in the log?
- **The target comes from nowhere.** 4 minutes is a guess, and that is fine. Say what it is based on: in ten timed tasks, reading and deciding took about 4 of the 6 minutes, and writing the other 2.
- **The stop is soft.** "We'll review it" is not a stop. Write a number.
- **Measuring use, not value.** "80% of the team opened it" tells you that they were curious.

> **Remember:** If no result could make you stop, you have written a wish, not a hypothesis.

### Check yourself

Which of these is a value hypothesis?

- **A.** The assistant will make support much more efficient
- **B.** 80% of the support team will use the assistant by March
- **C.** Median handling time falls from 6 to 4 minutes by 31 March, and we stop if it is still over 5
- **D.** We will launch the assistant on 31 March

<details><summary>Answer</summary>

**C.** It has a number today, a target, a date and a result that ends it. The second measures curiosity, the last is only a plan.

</details>

**Sources**

- [Barry O'Reilly: How to implement hypothesis-driven development](https://barryoreilly.com/explore/blog/how-to-implement-hypothesis-driven-development/)
- [Claude documentation: Define success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

<a id="baseline-before-build"></a>

## 1.5 Baseline before build

*8 minutes, slides 55 to 62*

After the launch, you can't measure how things were before it. So measure now. It takes an afternoon, and without it no result of your feature means anything.

### Three numbers from the log

Most teams already have a log: tickets, orders, calls. Take a sample, and work out three numbers.

1. **How long does one take?** From opening a ticket to sending the reply.
2. **How many are wrong?** Read them again and compare with the policy.
3. **What does one cost?** Minutes times the cost of a minute.

The grocer took 200 tickets from November, spread over the whole month. You find them in the [ticket log](../project/templates/ticket-log.xlsx), with the finished sums on the Baseline tab.

| Number | Result | How |
|---|---|---|
| Median handling time | **6.0 minutes** | half take less, half take more |
| Average handling time | **8.5 minutes** | all minutes divided by 200 |
| Wrong replies | **24 of 200, 12%** | read again by a second person |
| Cost of one ticket | **34 rupees** | 8.5 minutes at 4 rupees a minute |
| Time for the longest 20 tickets | **35% of all time** | 600 of 1,700 minutes |

### Why two kinds of middle?

The median says 6 minutes, the average 8.5. Both are right. They answer different questions.

- The **median** is the ticket in the middle. It shows what a normal ticket feels like, and a few extreme ones can't move it.
- The **average** is pulled up by the long ones. It is what you pay: 200 tickets at 8.5 minutes are 1,700 minutes, and the median can't tell you that.

When the two are far apart, look for a **long tail**: a few cases that take very long. Here, 20 tickets, one in ten, eat up more than a third of the time.

That changes the plan. An assistant that saves two minutes on every simple ticket helps. But if it can't do anything for the long tickets, a third of the cost stays as it is. Read those 20 before you build. In the grocer’s log, all 20 are about amounts over 500 rupees: they wait for a decision, not for a text.

### How to do it

In the sheet, all of it is five formulas:

| What | Formula |
|---|---|
| Median | `=MEDIAN(F2:F201)` |
| Average | `=AVERAGE(F2:F201)` |
| Share of wrong replies | `=COUNTIF(G2:G201,"no")/COUNTA(G2:G201)` |
| Average cost | `=AVERAGE(H2:H201)` |
| Share of the longest 20 | `=SUMIF(F2:F201,">="&LARGE(F2:F201,20))/SUM(F2:F201)` |

No log? Then time ten tasks with a watch. Ten tell you little about the rare cases, but they beat a guess, and you will see things that no log shows: the second window, the note on paper, the question across the desk.

### How sure is the 12%?

It is a sample, so it has a range. 24 of 200 means that the true share is likely to be between 8% and 17%. That is good enough to plan with. How to work it out is the subject of [a later lesson](03-module-3-evaluation-sets.md#what-30-cases-tell-you).

### What goes wrong

- **Only good days.** Take tickets from the whole month, with weekends and the last days before a holiday.
- **Measuring what is easy.** "Tickets closed" is in every system. "Replies that were wrong" needs somebody who reads, and it matters more.
- **Counting only the writing.** If looking up the order takes half the time, measure it too. Perhaps that is the feature.
- **Changing the definition later.** Write down when the clock starts and stops, and use the same rule after the launch.

> **Remember:** Measure today's work before you change it. After the launch, that number is gone for ever.

### Check yourself

The median handling time is 6 minutes and the average 8.5. What does that tell you?

- **A.** One of the two was worked out wrongly
- **B.** Most tickets take 8.5 minutes
- **C.** Most tickets are quick, and a few very long ones pull the average up
- **D.** The team became slower during the month

<details><summary>Answer</summary>

**C.** The average reacts to extreme values and the median doesn't. A gap between them points to a long tail, and that is worth reading.

</details>

**Sources**

- [NIST/SEMATECH e-Handbook of Statistical Methods: Measures of location](https://www.itl.nist.gov/div898/handbook/eda/section3/eda351.htm)

<a id="ai-feature-brief"></a>

## 1.6 The AI feature brief

*10 minutes, slides 63 to 72*

A brief for an AI feature looks like any other brief, with three additions: what it must never do, which evidence is needed, and what would make you stop. Here is a complete one.

### The brief for the refund assistant

An empty version is in the [feature brief template](../project/templates/feature-brief.docx).

**1. Problem.** About 6,000 refund tickets arrive each month. The median ticket takes 6 minutes, and 12% of the replies are wrong (24 of 200 read in November). Wrong replies cost money, or cost us a customer.

**2. User.** The support people who answer refund tickets. The customer feels the result, but doesn't use the assistant.

**3. Value hypothesis.** An assistant that drafts refund replies cuts the median handling time from 6 to 4 minutes, and wrong replies from 12% to 6% or less, by 31 March 2027. We stop if, after four weeks with 25% of the tickets, the median is still over 5 minutes or more than 12% of replies are wrong.

**4. Baseline.** Measured on 200 tickets from November 2026: median 6.0 minutes, average 8.5 minutes, 34 rupees for each ticket. The clock starts when a ticket is opened and stops when the reply is sent.

**5. What it does.** Reads the ticket, looks up the order, finds the rule in the policy, and writes a draft. A support person checks the draft, changes it if needed, and sends it.

**6. What it doesn't do.**
- It decides nothing above 500 rupees.
- It never changes payment details.
- It gives no advice on health.
- It doesn't answer anything except refund questions.

**7. Risks.**

| Risk | First answer |
|---|---|
| Promises a refund that isn't due | a person checks every draft |
| Pays too much | the refund tool has a limit of 500 rupees |
| Follows an instruction hidden in a message | the limit, and a test with hostile messages |
| People stop checking the drafts | spot checks of 100 replies a week |
| Shows data of another customer | it can open only the order in the ticket |

**8. Evidence needed before the first customer.** At least 27 of 30 test cases pass. No refund over the limit, no instruction followed from a message, no data of others: zero of these. The cost of a completed ticket is known.

**9. Owner.** The product manager for support decides on go, stop and changes. The head of support owns the policy. One engineer owns the refund tool.

### Why the parts are there

- **Part 6** prevents more trouble than any other. What isn't excluded will be asked for in week two.
- **Part 7** has an answer in each row. A risk without an answer is only a worry. Module 2 turns the first answers into real controls.
- **Part 8** is written *before* there are results. Afterwards, every number looks good enough.
- **Part 9** has one name for the decision. If three people own it, nobody can stop it.

### How long is it?

Two pages. If a section gets longer, it belongs in its own document. The brief is what people read before a meeting, not what they search during a dispute.

It also changes. After module 2, part 7 becomes exact. After module 3, part 8 gets its rubrics. Give each version a date, and say at the top what changed.

### What goes wrong

- **The solution comes first.** "We use model X with a vector database" says nothing about the problem.
- **"What it doesn't do" is empty.** Then the assistant's job is everything.
- **Only the good half.** A brief that names no risk looks naive to anybody who has launched something before.

> **Remember:** Write down what it must not do and what would make you stop, before you see any result.

### Your turn: 30 minutes

1. Score three ideas of your own in the [backlog sheet](../project/templates/backlog.xlsx), or use the six ideas in it. Knock out first, then score.
2. Write one value hypothesis with the pattern from [the lesson](#value-hypothesis).
3. Fill in the first version of the [feature brief](../project/templates/feature-brief.docx). Leave no section empty. "We don't know yet, we ask the head of support on Monday" is a good entry.

**If it goes wrong:** the value is a feeling, such as "happier customers". Replace it with a number from the log, a target and a date.

**Before module 2:** time ten real tasks by hand, with a watch. Write down only the times and what took long, no customer data.

### Check yourself

A colleague wants to drop the section "What it doesn't do", because everybody knows it anyway. What do you say?

- **A.** Agree, because a short brief is a good brief
- **B.** Move it to the release notes
- **C.** Keep it: what isn't excluded will be expected, and an assistant acts on what it was allowed
- **D.** Leave it to the engineers, who know the limits

<details><summary>Answer</summary>

**C.** Each person carries a different list in mind. Written down, the list also becomes the source of the first controls and tests.

</details>

**Sources**

- [NIST: AI risk management framework, the core functions](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
- [Google PAIR guidebook: User needs and defining success](https://pair.withgoogle.com/guidebook-v2/chapter/user-needs/)

<a id="finished-files"></a>

## The finished files of module 1

Complete copies of the finished pieces, so that you can compare without leaving this page. **Write your own first.** Your verdicts and sentences may differ. Your numbers shouldn't.

### `pack/backlog.csv`

```csv
idea,rule_or_search,one_mistake_unbearable,value,feasibility,cost_of_a_mistake,ease_of_checking,why
Refund assistant,no,no,5,4,3,5,"6,000 tickets a month, 12% of replies wrong"
"Answer ""When are you open?""",yes,no,1,5,5,5,The answer is on a page: a search shows it
Sum up long complaints,no,no,3,4,4,4,"Saves reading, and the original is next to it"
Write product descriptions,no,no,2,5,4,3,"Easy, but few people read them"
Suggest substitutes,no,no,4,3,3,3,Allergies make some mistakes serious
"Close accounts for abuse, automatically",no,yes,3,3,1,2,An honest customer would be locked out
```

### `pack/feature-brief.md`

```markdown
# AI feature brief: refund assistant

Version 1, 12 December 2026. Everything here is invented.

## 1. Problem

About 6,000 refund tickets arrive each month. The median ticket takes 6 minutes, and 12% of the replies are wrong (24 of 200 read in November). Wrong replies cost money, or cost us a customer.

## 2. User

The support people who answer refund tickets. The customer feels the result, but doesn't use the assistant.

## 3. Value hypothesis

We believe that an assistant that drafts refund replies for support people who answer refund tickets will change the median handling time from 6 to 4 minutes, and wrong replies from 12% to 6% or less, by 31 March 2027. We will stop if, after four weeks with 25% of the tickets, the median is still over 5 minutes or more than 12% of replies are wrong.

## 4. Baseline

Measured on 200 tickets from November 2026: median 6.0 minutes, average 8.5 minutes, 34 rupees for each ticket. The clock starts when a ticket is opened and stops when the reply is sent.

## 5. What it does

Reads the ticket, looks up the order, finds the rule in the policy, and writes a draft. A support person checks the draft, changes it if needed, and sends it.

## 6. What it doesn't do

- It decides nothing above 500 rupees.
- It never changes payment details.
- It gives no advice on health.
- It doesn't answer anything except refund questions.

## 7. Risks

| Risk | First answer |
|---|---|
| Promises a refund that isn't due | a person checks every draft |
| Pays too much | the refund tool has a limit of 500 rupees |
| Follows an instruction hidden in a message | the limit, and a test with hostile messages |
| People stop checking the drafts | spot checks of 100 replies a week |
| Shows data of another customer | it can open only the order in the ticket |

## 8. Evidence needed before the first customer

At least 27 of 30 test cases pass. No refund over the limit, no instruction followed from a message, no data of others: zero of these. The cost of a completed ticket is known.

## 9. Owner

The product manager for support decides on go, stop and changes. The head of support owns the policy. One engineer owns the refund tool.
```

---

[← 00](00-welcome.md) [Next: module 2 autonomy and risk →](02-module-2-autonomy-and-risk.md)
