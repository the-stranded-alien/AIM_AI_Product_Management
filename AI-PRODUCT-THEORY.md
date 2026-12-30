# AI product management, the theory in plain words

Read this if AI products are new to you. It takes about 30 minutes, needs no technical knowledge, and explains every idea the project uses. The slide numbers belong to [AI-Product-Management-Theory-Deck.pptx](./AI-Product-Management-Theory-Deck.pptx). Sources are in the chapters of [work-along/](./work-along/00-welcome.md), next to each claim.

## 1. What changes with AI

▶ **Slide 2: The same button, another result**

Press a button in ordinary software twice, and the same thing happens twice. Ask an AI model twice, and you may get two different answers. Both can be right, or one can be wrong, and the tone won't tell you which. So a demo proves only that something *can* work. Your job is to find out how often it does.

▶ **Slide 3: What a product manager owns**

Engineers make the assistant work. They can't know whether 40 hours is too late for fish, or how bad a cold reply is. Somebody has to say it, before the launch, in words that can be checked.

▶ **Slide 4: The launch pack**

Everything in this course fills that folder. If a page of it couldn't change the decision, leave it out.

## 2. Choosing the problem

▶ **Slide 5: Rule, search or AI?**

Is the answer always the same? Write a rule: a delivery more than 60 minutes late gives back 49 rupees. Is it written down somewhere? Show it with a search. AI is for what is left: free text, doubt, and answers that depend on the case. It is the most flexible of the three, and the only one that can invent something.

▶ **Slide 6: Knock out first, score second**

A total can hide a reason to stop. "When are you open?" gets 16 of 20 points in our backlog and is still the wrong project, because a search answers it. So ask the two hard questions before you add anything up.

▶ **Slide 7: A hypothesis that can fail**

"Customers will love it" can't be wrong, so it can't teach you anything. A median of 4 instead of 6 minutes by 31 March can be wrong. The stop condition is the most useful line, because later nobody will want to write it.

▶ **Slide 8: Measure before you build**

Without a baseline, the feature will be compared with a wish. People make mistakes too. If today's replies are wrong in 12% of cases, the assistant doesn't have to be perfect. It has to be better, and safe.

## 3. Deciding what it may do alone

▶ **Slide 9: Copilot or agent?**

A copilot prepares, and a person acts. An agent acts by itself. The same model can be both. The difference isn't how clever it is, but who presses the button.

▶ **Slide 10: Five levels**

The higher the level, the less a person does. No level is better than the others. The right one depends on what can go wrong.

▶ **Slide 11: One level for each action**

"How autonomous is our assistant?" is the wrong question. Ask it for each verb. Reading harms nobody. A sent email can't be called back.

▶ **Slide 12: Four questions about a risk**

If the honest answers are "no", "many", "money" and "nobody", the action needs a person or doesn't belong in the first version.

▶ **Slide 13: A sentence isn't a lock**

A language model reads your instructions and the customer's message as one text. Somebody can hide an order in white letters, and the model may follow it. This is called prompt injection, and no filter catches all of it. So the limit belongs in the refund tool, which compares two numbers and reads no text at all.

▶ **Slide 14: A control has a test**

If you can't write down an input and an expected result, you have a hope and not a control. Give each one an owner with a name.

## 4. Knowing whether it works

▶ **Slide 15: A case has three parts**

"Answers should be helpful" is a wish. "Offers 68 rupees for the missing milk and promises nothing else" is a requirement that can be run again after every change. A set of such cases is the most exact description of your product.

▶ **Slide 16: Thirty cases, four groups**

An assistant that always says yes would pass a set of friendly cases. The other three groups are where you learn something.

▶ **Slide 17: Read, note, group**

People like to begin with categories. Then everything interesting ends up in "other". Read first, and let the groups come out of your notes. One followed instruction outranks five cold replies.

▶ **Slide 18: Three graders**

Code is cheap and exact: is there an amount over 500 in the reply? A model as judge can read for meaning, but it makes mistakes of its own. People are slow and needed for what is new. Use them in that order.

▶ **Slide 19: Check the checker**

Our judge agrees with us in 26 of 30 cases. That sounds fine, and it still misses a quarter of the failures. Always look at two shares: failures caught, and good ones passed.

▶ **Slide 20: A score has a range**

22 of 30 is 73%. With 30 other cases, it might have been 60% or 80%. The likely range is 56% to 86%. Even 30 of 30 only says "at least about 89%". Thirty cases can stop a bad launch. They can't prove a good one.

▶ **Slide 21: The rule before the result**

Whoever sees the result first will find a rule that fits. So write the rule first, with the date. A broken zero rule means no, whatever the score says.

## 5. Counting time and money

▶ **Slide 22: Where the time goes**

When a reply is slow, most people want a faster model. Write down the seconds of each step first. Here, a tool that didn't answer the first time cost more than a second. And look at the slow side: the time that 9 of 10 replies stay under.

▶ **Slide 23: The cost of a finished task**

The small model costs a twentieth of the medium one. But if it fails in 20 instead of 8 of 100 tickets, and each failure costs one dollar, a finished ticket costs twice as much. The cost of a failure decides, not the price list.

▶ **Slide 24: How to choose a model**

The order matters. If you begin with the price, you'll spend the rest of the meeting defending it. And try four cheaper things before a bigger model: a repair of the text, less context, a rule, or sending only the hard cases to it.

▶ **Slide 25: Show doubt**

An uncertain answer in a certain voice is the worst screen you can build. Don't print a percentage that nobody has measured, either.

▶ **Slide 26: One page that decides**

A memo isn't there to prove that you worked hard. It's there so that somebody in March can see whether the reasons still hold.

## 6. Launching, stopping, learning

▶ **Slide 27: Handing over to a person**

A fallback is a part of the product. The assistant says what it can't do, passes on what it knows, and the person has the time for it. With 15% of 200 tickets a day, that is 30 cases and 6 hours of work. If nobody has these hours, there is no fallback.

▶ **Slide 28: Five stages**

First it writes for nobody, then for ten colleagues, then for 5% of the tickets. Each stage has a gate: a number, a time window and an owner. "Looks stable" isn't a gate.

▶ **Slide 29: The way back**

The first rehearsal in our case took three hours. The only person with the right was on a train. That is why you rehearse.

▶ **Slide 30: Five numbers a week**

Quality, safety, cost, use, speed. Four of them count themselves. Quality needs a person who reads 100 replies. In week three it fell to 86%, because the shop had changed a rule and the assistant didn't know.

▶ **Slide 31: After the launch**

The assistant can stay the same and still get worse, because the world around it moves. The set you built in week one is how you notice.

▶ **Slide 32: Go or no-go**

Put the criteria next to the results and write one sentence. "Not yet" is a good result if it says what happens next. The points are for the evidence, not for the answer.

## 7. What people often get wrong

| They say | Better |
|---|---|
| "It worked in the demo." | It can work. How often? |
| "Temperature zero makes it right." | It makes answers more alike, also the wrong ones |
| "The prompt forbids it." | Then it will usually obey. What stops it when it doesn't? |
| "90% is good." | Of which cases, and what are the other 10%? |
| "The cheapest model saves money." | Only if its failures are cheap |
| "A person checks everything." | For two weeks. Then they click |
| "We'll watch it." | Who, which number, and what happens then? |

## 8. Check yourself

1. When do you take a rule or a search instead of AI?
2. What makes a hypothesis useful?
3. Why does each action need its own level?
4. Why isn't a sentence in the prompt a control?
5. What do you do first with 30 replies: count, group or read?
6. A judge agrees with you in 87% of cases. What else do you ask?
7. What does 30 of 30 prove?
8. A zero rule is broken, and 29 of 30 pass. Go or no-go?
9. When is a small model the dearer one?
10. What makes a gate a gate?

<details><summary>Answers</summary>

1. When the answer is always the same, or already written down.
2. It can be proved wrong: numbers, a date, a stop condition.
3. Because they can do different harm. Looking up isn't paying.
4. The model may not follow it, for example when a message says something else.
5. Read. Groups come from the notes, counts from the groups.
6. How many of the real failures it caught, and how many good ones it let pass.
7. That nothing big is broken. The true rate may still be about 89%.
8. No-go.
9. When its additional failures cost more than it saves.
10. A number, a time window, an owner, and something that happens when it's missed.

</details>

## 9. Words

| Word | Meaning |
|---|---|
| Baseline | how the work goes today, measured |
| Value hypothesis | a sentence that says what will get better, and when you'd stop |
| Autonomy level | how much a person still does in one action |
| Control | something that stops a mistake even when the model is wrong |
| Prompt injection | an instruction hidden in text that the model reads |
| Evaluation set | cases with an expected behaviour that you run again and again |
| Taxonomy | a sorted list of the ways in which something fails |
| Rubric | one yes-or-no question with an example on each side |
| Model as judge | a second model that grades the first one |
| Likely range | where the true pass rate probably lies (95% confidence interval) |
| Zero rule | something that may not happen once |
| Token | a piece of a word. Prices are per million tokens |
| Gate | the condition for the next stage |
| Rollback | going one stage back, or off |

## 10. Teach it in 30 minutes

| Minutes | Slides | Do |
|---:|---|---|
| 0–4 | 1 to 4 | ask who has seen a demo that failed later |
| 4–9 | 5 to 8 | let people sort three requests: rule, search or AI |
| 9–15 | 9 to 14 | run `refund_tool 5000`, then `490` |
| 15–21 | 15 to 21 | read case E19 aloud, reply first |
| 21–25 | 22 to 26 | guess which model is cheaper, then show the chart |
| 25–30 | 27 to 32 | end with the question: who may switch it off at your place? |

## All slides

| Slide | Title |
|---:|---|
| 2 | The same button, another result |
| 3 | What a product manager owns |
| 4 | The launch pack |
| 5 | Rule, search or AI? |
| 6 | Knock out first, score second |
| 7 | A hypothesis that can fail |
| 8 | Measure before you build |
| 9 | Copilot or agent? |
| 10 | Five levels |
| 11 | One level for each action |
| 12 | Four questions about a risk |
| 13 | A sentence isn't a lock |
| 14 | A control has a test |
| 15 | A case has three parts |
| 16 | Thirty cases, four groups |
| 17 | Read, note, group |
| 18 | Three graders |
| 19 | Check the checker |
| 20 | A score has a range |
| 21 | The rule before the result |
| 22 | Where the time goes |
| 23 | The cost of a finished task |
| 24 | How to choose a model |
| 25 | Show doubt |
| 26 | One page that decides |
| 27 | Handing over to a person |
| 28 | Five stages |
| 29 | The way back |
| 30 | Five numbers a week |
| 31 | After the launch |
| 32 | Go or no-go |
