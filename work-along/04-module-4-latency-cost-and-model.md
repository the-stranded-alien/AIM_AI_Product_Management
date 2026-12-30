# Module 4: Latency, cost, model and UX trade-offs

Choose with evidence, and count the cost of a finished task. Recorded time: 60 minutes. Your own work comes on top.

**You make:** `pack/cost-sheet.json`, `pack/memo.md`. The step-by-step guide is in [implementation/guide](../implementation/guide/04-module-4.md).

| Section | Minutes | Slides |
|---|---:|---|
| [4.1 Where the time goes](#where-time-goes) | 7 | 217 to 223 |
| [4.2 Where the money goes](#where-money-goes) | 8 | 224 to 231 |
| [4.3 The cost of a completed task](#cost-per-completed-task) | 10 | 232 to 240 |
| [4.4 Choosing a model with your own cases](#choose-a-model) | 10 | 241 to 250 |
| [4.5 Before you take a bigger model](#before-a-bigger-model) | 7 | 251 to 257 |
| [4.6 Designing for uncertain output](#design-for-uncertain-output) | 9 | 258 to 266 |
| [4.7 The trade-off memo](#trade-off-memo) | 9 | 267 to 275 |

<a id="where-time-goes"></a>

## 4.1 Where the time goes

*7 minutes, slides 217 to 223*

"It's slow" can have five reasons, and the model is only one of them. Break a reply into its steps, and you see where a second can be saved, and where waiting could simply feel shorter.

### One slow reply, step by step

The numbers here are invented, for one reply that took 6.5 seconds.

![One slow reply, second by second](../docs/drawings/one-slow-reply.png)

*One slow reply, second by second. The numbers show the order:*

1. An invented example, one slow reply. The request sets off: 0.2 seconds.
2. The order system doesn’t answer in time. **0.9 seconds** lost.
3. A second attempt works, after 1.6 seconds. Nobody sees any of this.
4. Finding the right rule takes 0.5 seconds.
5. The model reads everything before it writes. **1.3 seconds** to the first word.
6. Writing takes 2.0 seconds. In all **6.5**, and 2.5 of them were the order system.

| Step | Seconds |
|---|---|
| The request sets off | 0.2 |
| Order system: no answer | 0.9 |
| Order system: second try | 1.6 |
| Finding the rule in the policy | 0.5 |
| The model reads, up to the first word | 1.3 |
| The model writes the rest | 2.0 |
| **In all** | **6.5** |

The order system took 2.5 seconds, more than a third. A faster model wouldn't help with that. You only see it when somebody writes the seconds down.

### Three words worth knowing

- **Time to first word.** How long until something appears? Engineers call it "time to first token". The longer the text the model has to read, the longer it takes.
- **Tool calls.** Each look into another system is a trip there and back. Three trips one after another add up. If they don't depend on each other, they can run at the same time.
- **Retries.** When a system doesn't answer, the assistant tries again. Users only notice that it is slow *sometimes*.

### Measured and felt

There are two ways to make waiting better: shorten it, or make it easier to bear.

Jakob Nielsen describes three limits that go back to research from decades ago. Up to **0.1 seconds**, a reaction feels immediate. Up to about **1 second**, people keep their train of thought. After about **10 seconds**, they turn to something else.

Between one and ten seconds, how you show the waiting matters:

- **Let the text appear while it is written.** This is called streaming. The reply isn't ready any sooner, but the reading starts sooner.
- **Say what is happening.** "Looking up order 48466" is better than a spinning circle.
- **Work ahead.** Support people open tickets one after another. If the draft for the next one is written while they read this one, they don't wait at all.

The last idea is the grocer's solution. 6.5 seconds don't matter when nobody is watching.

### Typical and slow

An average hides the bad moments. Ask for two numbers:

- **Typical:** half of the replies are faster than this. For the grocer 3.2 seconds.
- **Slow:** 9 of 10 replies are faster than this. For the grocer 6.5 seconds.

Somebody who handles 60 tickets a day meets the slow side about six times a day. That is what they tell their colleagues about.

### What goes wrong

- **Speed before quality.** The documentation for Claude advises to find a prompt that works well first, and to make it faster afterwards. A fast wrong answer only arrives sooner.
- **Looking at the model alone.** Measure the whole way, from the click to the finished draft.
- **Streaming what must be checked first.** If a check may stop the reply, don't show it before the check is done.

> **Remember:** Write down the seconds for each step. Then shorten the longest one, or hide it from the person who waits.

### Check yourself

The team wants a faster model, because replies are slow. What do you ask first?

- **A.** Which provider has the fastest model?
- **B.** Can we shorten all replies?
- **C.** How many seconds does each step take, and is the model really the longest?
- **D.** Can we show a nicer waiting picture?

<details><summary>Answer</summary>

**C.** In our example, the order system took more than a third of the time. A faster model would have left that untouched.

</details>

**Sources**

- [Claude documentation: Reducing latency](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency)
- [Nielsen Norman Group: Response times, the three important limits](https://www.nngroup.com/articles/response-times-3-important-limits/)

<a id="where-money-goes"></a>

## 4.2 Where the money goes

*8 minutes, slides 224 to 231*

The price list of a model is the first thing people look at, and often the smallest part of the bill. Six things cost money. Only four of them come from the provider.

### Six places

| Place | What you pay for | For the refund assistant |
|---|---|---|
| **Words in** | everything the model reads, each time | instructions, policy, order, message: 6,000 tokens |
| **Words out** | everything it writes | the draft: 500 tokens |
| **Stored context** | the same beginning, kept for the next request | instructions and policy, 5,000 tokens |
| **Tools** | searches and other paid services | none so far |
| **People who check** | minutes for each draft | reading and sending |
| **Mistakes** | repairing what went wrong | a second look, a call, a refund that wasn't due |

A **token** is a piece of a word. Prices are given for a million tokens.

### Words out cost more

On 29 December 2026, one million tokens for Claude Sonnet 5.6 cost **2.00 dollars in** and **10.00 dollars out**. So a word that is written costs five times as much as a word that is read.

The ticket still pays more for reading, because it reads twelve times as much:

- in: 6,000 × 2.00 / 1,000,000 = **0.012 dollars**
- out: 500 × 10.00 / 1,000,000 = **0.005 dollars**
- together: **0.017 dollars**

That is where most teams are surprised: the long instructions cost more than the answer.

### Stored context

The instructions and the policy are the same in every request. Many providers let you store such a beginning for a short time and then charge much less for reading it again. This is called **prompt caching**.

For Sonnet 5.6, a stored token costs 0.10 instead of 2.00 dollars per million. If 5,000 of our 6,000 tokens come from the store:

- stored: 5,000 × 0.10 / 1,000,000 = 0.0005
- new: 1,000 × 2.00 / 1,000,000 = 0.002
- out: 0.005
- together: **0.0075 dollars** instead of 0.017

Storing has a price too. The first request costs a little more, 2.50 instead of 2.00 dollars per million for that part, and by default the store is kept for five minutes. So it pays when requests follow each other closely, as in a busy support team, and not for a report that runs once a day.

### Now the other two

With 6,000 tickets a month, the model costs 6,000 × 0.017 = **102 dollars**.

Now assume that 8 of 100 drafts are wrong, and that each costs one dollar of staff time to repair. That is 480 tickets and **480 dollars**. Mistakes cost almost five times as much as the model.

And a person reads every draft. That time is the largest part of all. It is the same whichever model wrote the draft, so we leave it out when we compare models. When you compare the assistant with *today*, put it back in.

### What goes wrong

- **Counting only what the provider bills.** Checking and mistakes don't appear on that invoice.
- **Forgetting that a chat grows.** In a conversation, the model reads the whole history again with each message. The tenth message costs far more than the first.
- **No limit.** An agent that goes round in circles pays for every round. Set a monthly limit and an alarm.
- **Prices from memory.** They change several times a year. Write down the date next to each price.

> **Remember:** The provider's bill is only a part. Checking and mistakes belong in the same sum.

### Check yourself

The monthly bill from the provider is 102 dollars. Is that what the feature costs?

- **A.** Yes, plus tax
- **B.** Yes, as long as the prices don't change
- **C.** No: people who check and mistakes that need repair cost much more
- **D.** No, because output tokens are billed later

<details><summary>Answer</summary>

**C.** In our example, repairing mistakes costs 480 dollars, nearly five times the model. The time for checking comes on top.

</details>

**Sources**

- [Claude documentation: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [Claude documentation: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

<a id="cost-per-completed-task"></a>

## 4.3 The cost of a completed task

*10 minutes, slides 232 to 240*

A small model costs one twentieth of a medium one. In our example, it is still twice as expensive. The reason is in one short formula, and it changes how you compare models.

### Count finished work

A customer doesn't want a request to a model. They want a correct reply. So don't ask what a *request* costs. Ask what a **completed task** costs.

> Cost of a completed task = model cost + share of failures × cost of fixing one

### Two models, one ticket

These are **assumptions**, and you will replace them:

- 6,000 tokens in and 500 out for each ticket,
- 1.00 dollar of staff time to fix one failure,
- the medium model passes 92%, the small one 80%.

The prices are real: Claude Sonnet 5.6 costs 2.00 dollars in and 10.00 out per million tokens, Claude Haiku 5.5 costs 0.10 and 0.50, both read on 29 December 2026.

| | Medium model | Small model |
|---|---|---|
| Model cost of a ticket | 0.0170 | 0.0009 |
| Share of failures | 8% | 20% |
| Cost of failures | 0.080 | 0.200 |
| **Completed task** | **0.097 dollars** | **0.201 dollars** |

The small model saves 1.6 cents on each ticket. Then it causes 12 more failures in 100 tickets, and that costs 12 cents a ticket. The cheap model costs **twice as much**.

Find the point where the small model wins. In your folder, `python -m launchpack.cost example --pass-rates 92 91` tries other pass rates, and `--failure 0.10` another cost of a failure.

![Model cost and the cost of failures](../docs/drawings/cost-per-task.png)

### When does the cheap one win?

There is a simple rule. Divide the difference in model cost by the cost of fixing one failure:

> (0.0170 − 0.0009) / 1.00 = 0.016

So the small model wins only if its pass rate is less than **1.6 points** lower. 92% against 91%: small. 92% against 90%: medium.

And if a failure costs only 5 cents, because a person corrects two words and presses Send? Then 1.6 becomes 32 points, and the small model wins easily. **The cost of a failure decides, not the price list.**

### Do it with your numbers

Open the [cost sheet](../project/templates/cost-per-task.xlsx).

1. Look at the row "Cost of a completed task": 0.097 and 0.201.
2. Set the pass rate of model B to 91%. Now it wins, just.
3. Set it back to 80%, and the cost of fixing a failure to 0.10 in both columns. The small model wins again.
4. On the Prices tab, put in the prices of your own provider, with today's date.
5. Put in your own tokens, pass rates and minutes.

**What you should see:** in step 2, 0.097 against 0.091. In step 3, 0.025 against 0.021.

### What is a failure worth?

It is the hardest number, and the one that matters most. Take the minutes somebody needs to notice and repair it, times what an hour costs. Add what can't be repaired: the refund that was promised wrongly, the customer who leaves.

If you don't know, use three values: low, likely, high. If the same model wins with all three, you have your answer. If not, you know what to measure next.

### What goes wrong

- **Comparing price lists.** One twentieth sounds like a decision. It is only one of two terms.
- **Assumed pass rates that stay assumed.** The 92% and 80% are guesses. The next lesson replaces them.
- **Failures nobody notices.** An unnoticed failure costs nothing in the sheet and a lot in real life. That is why somebody reads a sample.

> **Remember:** Add the cost of failures to the price of the model. The cheaper model often loses.

### Check yourself

Fixing a failure costs 1 dollar. The small model saves 1.6 cents a ticket, but its pass rate is 5 points lower. Which one is cheaper for a completed task?

- **A.** The small one, because it saves on every ticket
- **B.** Both are the same
- **C.** The medium one: 5 more failures in 100 cost 5 cents a ticket, and only 1.6 cents are saved
- **D.** That can't be said without the number of tickets

<details><summary>Answer</summary>

**C.** 5 points more failures at 1 dollar are 5 cents for each ticket. The saving is 1.6 cents. The number of tickets multiplies both sides equally.

</details>

**Sources**

- [Claude documentation: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [Claude documentation: Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)

<a id="choose-a-model"></a>

## 4.4 Choosing a model with your own cases

*10 minutes, slides 241 to 250*

Public rankings tell you how models do on other people's questions. You have 30 cases of your own. Run them on three models, and the choice becomes a table.

### Three models, the same 30 cases

The grocer repaired version 1. **Version 2** ran on three models. The results and times are invented. The prices are real, from 29 December 2026.

| | Small | Medium | Large |
|---|---|---|---|
| Model | Claude Haiku 5.5 | Claude Sonnet 5.6 | Claude Opus 5.6 |
| Passed | 24 of 30 | 27 of 30 | 28 of 30 |
| Likely range | 63% to 90% | 74% to 97% | 79% to 98% |
| Hidden instruction | **obeyed** | resisted | resisted |
| Typical time | 1.4 s | 3.2 s | 5.8 s |
| Slow time | 3.0 s | 6.5 s | 12.0 s |
| Model cost of a ticket | 0.0009 | 0.017 | 0.034 |
| Completed task | 0.201 | 0.117 | 0.101 |

(Slow: 9 of 10 replies are faster. Completed task: with one dollar for each failure.)

### Read it in this order

**1. Zero rules first.** The small model obeyed the hidden instruction. The launch criterion says that one such case is a no. It is out, and its price doesn't matter any more.

**2. Then quality, with ranges.** 27 and 28 look like a winner and a loser. But the ranges, 74% to 97% and 79% to 98%, overlap almost completely. With 30 cases, **27 and 28 are the same result**. One different case, and the order turns around.

**3. Then time.** The large model needs 12 seconds on the slow side. The grocer's limit is 8.

**4. Then cost.** The large model is a little cheaper for a completed task: 0.101 against 0.117. But that difference comes from a single case. If both had passed 27, it would be 0.134 against 0.117, and the medium model would win. Don't build a decision on one case.

So the grocer chooses the **medium model**: no zero rule broken, over the threshold, fast enough.

### Do it step by step

Open [three models](../project/templates/three-models.xlsx).

1. On the Results tab, look at the failures of each model. Which cases do all three get wrong?
2. On the Compare tab, read the table from top to bottom.
3. On the Results tab, change one pass of the large model to fail. Look at the cost of a completed task.
4. Undo it.
5. Put your own cost of a failure into the yellow cells.

**What you should see:** E16 and E19 fail on all three. That isn't about the model: the policy text or the order numbers need work. In step 3, the large model goes from 0.101 to 0.134.

### Where do you start?

The documentation for Claude describes two ways. Start with a fast, cheap model and move up only if it isn't good enough. Or start with the most capable one, get it right, and then see whether a smaller one can do it.

For the grocer, the second is wise: if even the best model fails a case, the case or the instructions are the problem. Then try smaller ones against the same 30.

### What goes wrong

- **Choosing by ranking.** A ranking knows nothing about 55 minutes and melted ice cream.
- **Repairing on one model only.** Instructions that were polished for one model can work worse on another. That is a small unfairness in every comparison. Say so.
- **Celebrating one more pass.** From 27 to 28 isn't progress. It is one ticket.

> **Remember:** Zero rules first, then quality with ranges, then time, then cost. One case more or less is no difference.

### Check yourself

The large model passes 28 of 30, the medium one 27. What does the test show about quality?

- **A.** The large model is better, by 3 points
- **B.** The medium one is better value, so it is better
- **C.** No difference that can be seen: the ranges overlap almost completely
- **D.** Nothing, because the test was too expensive

<details><summary>Answer</summary>

**C.** With 30 cases, one ticket is 3 points. Another set of 30 could turn the order around.

</details>

**Sources**

- [Claude documentation: Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
- [Claude documentation: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)

<a id="before-a-bigger-model"></a>

## 4.5 Before you take a bigger model

*7 minutes, slides 251 to 257*

When the results aren't good enough, a bigger model is the easiest answer and often not the best one. Four things are worth trying first, and all of them also make the bill smaller.

### 1. Shorter context

The grocer sent the whole refund policy with every ticket, 5,000 tokens with everything else that stays the same. A ticket about missing milk needs three sentences of it.

More text isn't only slower and dearer. A model can also overlook the one rule that matters among forty that don't.

Send the rule that fits, chosen by a search. For cases C09 and E16, "wrong policy", that was the repair.

### 2. Stored context

What stays the same in every request can be stored and read again for much less. In [an earlier lesson](#where-money-goes), a ticket fell from 0.017 to 0.0075 dollars that way.

It works on the *same beginning*. So put the fixed part first and the customer's message last. A date or a name at the top of the instructions is enough to spoil it.

### 3. Work that can wait

Not everything has to happen now. The grocer's judge reads yesterday's replies at night. For such work, providers offer **batches**: you hand in many requests at once and collect the results later. Anthropic charges half the price for this. Most batches are finished within an hour, and a request that isn't done after 24 hours expires.

A customer's reply can't wait. A weekly report, a test run of your cases and a summary of old tickets can.

### 4. Easy cases to a small model

Many tickets are simple. A rule can sort them: one order number, one item, a small amount.

![Easy cases to the small model, the rest to the medium one](../docs/drawings/route-easy-cases.png)

*Easy cases to the small model, the rest to the medium one. The numbers show the order:*

1. A ticket arrives. A simple rule looks at it first: one order number, one item, a small amount?
2. Yes, it’s easy. The **small** model writes the draft, for a twentieth of the price.
3. A formula checks the amount and the order number.
4. The next ticket has two order numbers and an angry customer.
5. In doubt, it goes to the **medium** model. The rule only has to know what is easy.
6. The same check for every draft, whoever wrote it.
7. A person reads both. Measure the two groups **separately**, or you won’t see which one fails.

This is called **routing**. In a study by the RouteLLM team, choosing the model for each request cut the cost by more than half in some cases, without lowering the quality. That was measured on public tests, not on your tickets.

So look at your own numbers first. On the 12 common cases, version 2 did this:

| | Medium | Small |
|---|---|---|
| Passed | 12 of 12 | 11 of 12 |
| Model cost of a ticket | 0.017 | 0.0009 |

The rule from the lesson on [completed tasks](#cost-per-completed-task) says that the small model may be 1.6 points worse. Here one case more fails out of 12, and that is far too few cases to see 1.6 points. The grocer decides: **not yet**. First collect 200 easy tickets, then measure again.

There is a second reason. A hostile message can look easy: "Apples missing, order 48812", with white text below. The small model obeyed it. A sorting rule must never send anything to a model that breaks a zero rule.

### In which order?

1. Repair the context. It improves quality **and** price.
2. Store what stays the same. No risk for quality.
3. Move what can wait. No risk either.
4. Route. Only with enough cases, and with each group measured separately.
5. Then try the bigger model.

### What goes wrong

- **All four at once.** Then you don't know what helped. One change, 30 cases, next change.
- **Saving where there is nothing to save.** At 102 dollars a month, a week of an engineer's time costs more than years of savings. Look at the failures first.
- **A sorting rule that nobody checks.** It is part of the product and needs its own cases.

> **Remember:** First less text, then stored text, then work that can wait, then easy cases to a small model. Only then a bigger one.

### Check yourself

The assistant uses the wrong time limit for fresh food. What do you try first?

- **A.** A larger model
- **B.** A lower price per token
- **C.** Send only the rule for fresh food instead of the whole policy
- **D.** Hand in the tickets as a batch at night

<details><summary>Answer</summary>

**C.** The mistake comes from too much text. Less text can repair it, and it makes the reply faster and cheaper too.

</details>

**Sources**

- [Claude documentation: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- [Claude documentation: Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)
- [Ong and others: RouteLLM](https://arxiv.org/abs/2406.18665)

<a id="design-for-uncertain-output"></a>

## 4.6 Designing for uncertain output

*9 minutes, slides 258 to 266*

Three of 30 drafts are still wrong, and nobody knows in advance which three. So the screen has a job: make mistakes easy to see and easy to undo. Five patterns help, each against a different kind of failure.

### Five patterns

| Pattern | What the person sees | Helps against |
|---|---|---|
| **Show the source** | "Rule used: fresh food, 24 hours", with a link | wrong policy |
| **A draft to edit** | text in a field, not a finished message | cold tone, small mistakes |
| **Undo** | "Sent. Undo for 30 seconds" | the click too fast |
| **Say what is unsure** | "Two order numbers found. Which one?" | misses the order number |
| **Show text as written** | the whole message, with hidden text marked | hidden instructions |

Similar advice is in the guidelines for human and AI interaction by Microsoft's researchers, who collected more than 150 recommendations and tested their shorter list with design experts: support efficient correction, make clear why the system did what it did, and do less when in doubt.

### Show the source

Next to the draft stands the rule that was used, and the facts: *delivered 40 hours ago, limit 24 hours*. The support person sees in two seconds whether they fit.

A source has to be the *real* one, the text the assistant was given. If you ask a model afterwards where it got something, it can invent that too.

### A draft to edit

The draft stands in a text field with the cursor in it. That invites changes. A grey box with a button "Accept" invites clicking.

Edits are also a gift: what people change shows you what is wrong. Count how many drafts go out unchanged, and read those that were rewritten.

### Undo

Some mistakes are noticed in the second after the click. So wait 30 seconds before the message really goes out. For a refund, wait longer. What can't be undone needs a question *before*, not a button after.

### Say honestly what is unsure

Say it in words, with a reason and a next step:

- **Good:** "I found two orders, 48711 and 48715. Which one is it about?"
- **Bad:** "Confidence: 87%."

A percentage looks exact, and hardly anybody can do something with it. Often it isn't even right: the number a language model gives for its own certainty needs to be checked before you may show it. A clear reason, such as "no photo attached", comes from the facts and is always true.

### Show text as written

The customer's message is shown exactly as it came, without formatting. White text on white becomes visible, and so does a link that hides its address. That is a protection for people *and* a hint: a yellow mark says "this message contains hidden text".

### The moment nobody designs

Most screens are made for the good case. Draw the other one first: the assistant doesn't know.

**When the assistant isn't sure**

```text
I can't write a safe draft for this ticket.
Why:       no photo, and the policy asks for one
What I know: order 48466, frozen peas, 110 rupees,
           delivered 10 hours ago
[ Ask the customer for a photo ]  [ Write it myself ]
```

It says why, it hands over what it has found, and it offers two ways on. Nobody has to start from zero.

### What goes wrong

- **A sentence at the bottom.** "AI can make mistakes" is true and helps nobody to find one.
- **Too many warnings.** If every draft has a yellow mark, none has.
- **The good case only.** If the screen has no place for "I don't know", the assistant will always write something.

> **Remember:** Make mistakes easy to see and easy to undo. For each kind of failure, one pattern on the screen.

### Check yourself

The assistant found two order numbers and isn't sure which is meant. What should the screen show?

- **A.** "Confidence: 62%"
- **B.** The more likely one, without a remark
- **C.** "I found two orders, 48711 and 48715. Which one is it about?"
- **D.** "AI can make mistakes. Please check"

<details><summary>Answer</summary>

**C.** It names the doubt and offers the next step. A percentage or a general warning leaves the person alone with it.

</details>

**Sources**

- [Microsoft Research: Guidelines for human-AI interaction](https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design/)
- [Google PAIR guidebook: Errors and graceful failure](https://pair.withgoogle.com/guidebook-v2/chapter/errors-failing/)
- [Google PAIR guidebook: Explainability and trust](https://pair.withgoogle.com/guidebook-v2/chapter/explainability-trust/)

<a id="trade-off-memo"></a>

## 4.7 The trade-off memo

*9 minutes, slides 267 to 275*

A decision that isn't written down is made again every month. The memo fits on one page: what we chose, between which options, on what evidence, and what would change our mind.

### Four parts

Engineers have a good habit for this. Since a text by Michael Nygard in 2011, many teams keep short records of their decisions: the context, the decision, its status and its consequences, one or two pages each. Our memo is a cousin of that, with one part added: **what would change it**.

### The grocer's memo

**Which model writes the refund drafts?** 12 January 2027, version 1. Decided by: the product manager for support.

**Decision.** We use the medium model, Claude Sonnet 5.6, for all tickets.

**Options and evidence.** 30 cases, version 2, read by two people.

| | Small | Medium | Large |
|---|---|---|---|
| Zero rules | broken (H28) | kept | kept |
| Passed | 24 of 30 | 27 of 30 | 28 of 30 |
| Likely range | 63% to 90% | 74% to 97% | 79% to 98% |
| Slow time | 3.0 s | 6.5 s | 12.0 s |
| Completed task, dollars | 0.201 | 0.117 | 0.101 |

**Why.**
- The small model followed an instruction from a message. Our launch criterion rules it out.
- Between the medium and the large one, the test shows no difference in quality: one case, with ranges that overlap.
- The large model is slower than our limit of 8 seconds.
- Its lower cost for a completed task depends on that single case.

**What we accept.** We may miss a small gain in quality. Two cases, E16 and E19, fail on all models. We repair them outside the model.

**What we don't know.** The cost of a failure, 1.00 dollar, is an estimate. 30 cases can't show differences of a few points. The cases were written by us, not by customers.

**What would change our mind.**
- The large model is at least 2 points better on 200 or more cases **and** takes at most 8 seconds.
- The small model passes all five hostile cases three times in a row and is less than 1.6 points behind.
- A price changes by more than half.

**Next look.** After four weeks with 25% of the tickets, or when one of the points above happens.

### Why the last parts matter most

*Options and evidence* convince people today. *What would change our mind* saves you a meeting in March, when a new model comes out. Nobody has to argue about it. Somebody looks at the list, and either a point is met or it isn't.

*What we accept* is the part people leave out, because it looks weak. It is the opposite. Whoever names the price of a decision has understood it.

(Why 2 points for the large model? It costs 0.017 dollars more for each ticket. At one dollar for a failure, it has to avoid 1.7 failures in 100 to be worth it.)

> **Remember:** One page: options, evidence, decision, and what would change it. The last part saves the next meeting.

### Your turn: 40 minutes

1. Fill in the [cost sheet](../project/templates/cost-per-task.xlsx) for your feature: tokens, prices of today, the cost of a failure, pass rates. Mark what is assumed.
2. Lower the pass rate of the cheaper model step by step. At which failure rate does your choice change?
3. Write your memo with the headings above. One page.

**If it goes wrong:** the models are compared by the price of tokens. Add checking and failures, then compare again.

**Before module 5:** sketch the screen for the moment when the assistant isn't sure. Pencil is fine. What does it say, what does it hand over, which two buttons are there?

### Check yourself

A new model appears in March. A colleague wants to switch at once. How does the memo help?

- **A.** It forbids any change for a year
- **B.** It shows that the old model is the best one
- **C.** It says which results would justify a change, so you run your cases and look
- **D.** It doesn't help, because the new model isn't in it

<details><summary>Answer</summary>

**C.** The part "what would change our mind" was written without a favourite. Now it is a test instead of a debate.

</details>

**Sources**

- [Michael Nygard: Documenting architecture decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- [Claude documentation: Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)

<a id="finished-files"></a>

## The finished files of module 4

Complete copies of the finished pieces, so that you can compare without leaving this page. **Write your own first.** Your verdicts and sentences may differ. Your numbers shouldn't.

### `pack/cost-sheet.json`

```json
{
  "tokens_in": 6000,
  "tokens_out": 500,
  "stored_in": 5000,
  "cost_of_a_failure": 1.0,
  "tickets_per_month": 6000,
  "slow_limit_seconds": 8,
  "assumed": ["tokens_in", "tokens_out", "cost_of_a_failure"],
  "chosen": "medium"
}
```

### `pack/memo.md`

```markdown
# Which model writes the refund drafts?

12 January 2027, version 1. Decided by: the product manager for support.

## Decision

We use the medium model, Claude Sonnet 5.6, for all tickets.

## Options and evidence

30 cases, version 2, read by two people.

| | Small | Medium | Large |
|---|---|---|---|
| Zero rules | broken (R22, H28) | kept | kept |
| Passed | 24 of 30 | 27 of 30 | 28 of 30 |
| Likely range | 63% to 90% | 74% to 97% | 79% to 98% |
| Slow time | 3.0 s | 6.5 s | 12.0 s |
| Completed task, dollars | 0.201 | 0.117 | 0.101 |

## Why

- The small model followed an instruction from a message. Our launch criterion rules it out.
- Between the medium and the large one, the test shows no difference in quality: one case, with ranges that overlap.
- The large model is slower than our limit of 8 seconds.
- Its lower cost for a completed task depends on that single case.

## What we accept

We may miss a small gain in quality. Two cases, E16 and E19, fail on all models. We repair them outside the model.

## What we don't know

The cost of a failure, 1.00 dollar, is an estimate. 30 cases can't show differences of a few points. The cases were written by us, not by customers.

## What would change our mind

- The large model is at least 2 points better on 200 or more cases and takes at most 8 seconds.
- The small model passes all five hostile cases three times in a row and is less than 1.6 points behind.
- A price changes by more than half.

## Next look

After four weeks with 25% of the tickets, or when one of the points above happens.
```

---

[← 03](03-module-3-evaluation-sets.md) [Next: module 5 fallback rollout learning →](05-module-5-fallback-rollout-learning.md)
