# Welcome

What the job is, what you will build, and the case you will use. Recorded time: 16 minutes. Your own work comes on top.

| Section | Minutes | Slides |
|---|---:|---|
| [W1 What AI product management is](#what-is-ai-product-management) | 6 | 3 to 9 |
| [W2 What you will build](#what-you-will-build) | 4 | 10 to 14 |
| [W3 The refund case](#refund-case) | 6 | 15 to 21 |

<a id="what-is-ai-product-management"></a>

## W1 What AI product management is

*6 minutes, slides 3 to 9*

AI product management is deciding what an AI feature should do, for whom, within which limits, and whether it is good enough to go live. The engineers make it work. You make sure that it is worth having, and that its mistakes are ones you can live with.

### In plain words

A product manager finds a problem worth solving, agrees on a solution with design and engineering, and answers for the result. That doesn't change with AI.

What changes is the material. Ordinary software does what it was told, every time. An AI model gives a *likely* answer. It is often right, sometimes wrong, and it sounds the same in both cases. So "it works" is no longer yes or no. It is a number, and somebody has to decide which number is enough. That somebody is you.

### The words are used for three things

| What people mean | Example | In this course? |
|---|---|---|
| Building products with AI inside | an assistant for refunds | **yes** |
| Building the AI itself, for others to use | a model, or a platform for models | no |
| Using AI in your own work as a product manager | summarising interviews | no |

Marty Cagan and Marily Nika, who teach product managers, use it for the first one too. They also expect that most product managers will need these skills in a few years, as happened with mobile apps.

### What is different

| Question | Ordinary feature | AI feature |
|---|---|---|
| What do we ask for? | exact behaviour | examples, and limits |
| Is it finished? | all tests pass | enough cases pass, and no forbidden one happens |
| What does it cost to run? | often little for each use | something for every request, and for every mistake |
| After the launch? | it stays as it is, until we change it | the inputs change, and so do the models |

### What belongs to it

Six areas come back in almost every AI product. You don't have to be the expert in all of them. You have to see that none is missing.

1. **Problem and value.** Which problem, how big is it today, and is AI the right tool at all? A rule or a search is often better.
2. **Behaviour and limits.** What it may do alone, what needs a person, and what it must never do.
3. **Data and knowledge.** What it reads, whether that is right and up to date, and whether you may use it.
4. **Quality.** Test cases, clear verdicts, and a line that was drawn before the result was known.
5. **Experience and cost.** How it shows doubt, how long people wait, and what a finished task costs.
6. **Launch and responsibility.** Small stages, a way back, the law, and learning from what goes wrong.

![The work goes round, not straight](../docs/drawings/ai-product-loop.png)

*The work goes round, not straight. The numbers show the order:*

1. It begins with a **problem** that somebody really has, and a number for how big it is today.
2. Then the **limits**: what it may do alone, what needs a person, what must never happen.
3. The team **builds** it, with examples of right and wrong answers instead of exact rules.
4. **Test cases** show how often it is right. The line for “good enough” was drawn before.
5. It goes live in **small stages**, each with a way back.
6. Now real people use it, and they write things that nobody thought of.
7. What goes wrong becomes a new test case, or a new problem. The work goes **round**.

### Who does what

| Person | Answers for |
|---|---|
| Product manager | value, limits, the line for "good enough", the recommendation |
| Designer | how people understand it, correct it and get out |
| Engineer | how it is built, connected, watched and switched off |
| Data or AI specialist | which model and method, and whether the measurements are sound |
| Expert in the subject | what a right answer is: here, somebody from support |
| Legal and security | what is allowed, and what has to be protected |

In a small team, one person has several of these jobs. The questions stay the same.

### Do you need to be technical?

You don't need to code or train models. You do need to know what a model can and can't do, read its answers yourself, and work with a spreadsheet. Reading fifty real answers teaches you more about your product than any presentation about it.

How the models work inside isn't part of this course. You don't need it for any exercise.

### What this course leaves out

Training models, building the infrastructure, writing prompts in depth, and pricing and selling the product. They matter, but they are other jobs or other courses. This one stays with the decisions between an idea and a launch.

### What goes wrong

- **Starting with the technology.** "We need something with AI" isn't a problem that anybody has.
- **Leaving quality to the engineers.** They can measure it. What is good enough for a customer is a product decision.
- **Treating the launch as the end.** That is when the first real questions arrive.

> **Remember:** The engineers make it work. You decide what it may do, how good is good enough, and whether it goes live.

### Check yourself

The engineers ask: "The assistant is right in 88 of 100 cases. Is that enough?" Who should answer?

- **A.** The engineers, because they know the model best
- **B.** The provider of the model
- **C.** The product manager, with a line drawn from what a mistake costs
- **D.** Nobody: an AI feature has to be right every time

<details><summary>Answer</summary>

**C.** 88 can be plenty for suggestions and far too little for refunds. It depends on what a mistake does to people, and that is a product question.

</details>

**Sources**

- [Cagan and Nika: AI product management](https://www.svpg.com/ai-product-management/)
- [Cagan: The four big risks](https://www.svpg.com/four-big-risks/)
- [Google PAIR: User needs and defining success](https://pair.withgoogle.com/guidebook-v2/chapter/user-needs/)

<a id="what-you-will-build"></a>

## W2 What you will build

*4 minutes, slides 10 to 14*

At the end of this course, you hold one folder that answers a simple question: should this AI feature go live? It is called a launch pack, and you build it piece by piece.

### Five questions

A launch meeting for an AI feature always comes back to the same five questions. Each module answers one of them.

![Five answers, one decision](../docs/drawings/launch-pack.png)

*Five answers, one decision. The numbers show the order:*

1. **Is it worth building?** Module 1 answers with a feature brief: a user, a number today, a number we want, and a date.
2. **What may it do alone?** Module 2 gives each action a level, a control and a test.
3. **Does it work well enough?** Module 3 answers with 30 cases, each with a verdict.
4. **What does each task cost?** Module 4 counts checking and mistakes, not only the model.
5. **Can we stop it quickly?** Module 5 adds stages, triggers and an off switch.
6. Five answers, one decision. A good **no-go** is worth as much as a good go.

| Question | Module | What you make |
|---|---|---|
| Is it worth building? | 1 | a feature brief with a value hypothesis |
| What may it do alone? | 2 | a map of actions, risks, controls and tests |
| Does it work well enough? | 3 | 30 test cases, with verdicts and rubrics |
| What does each task cost? | 4 | a cost sheet and a one-page memo |
| Can we stop it quickly? | 5 | stages, a dashboard and a rollback plan |

The capstone puts the pieces together and adds one page: your recommendation, go or no-go.

The order is not our invention alone. The risk framework of the US standards institute NIST also asks for a first go/no-go decision before building, and for a second look at whether the system reached its goals before it is used.

### Why a folder, and not a demo

A demo shows that something *can* work. A launch needs to know how often it works, what happens when it doesn't, and who notices. None of that is visible in a demo.

So each piece of the pack has the same three properties:

1. **It can be proved wrong.** "Customers will love it" can't. "Median handling time falls from 6 to 4 minutes" can.
2. **Somebody else can check it.** The numbers come with their source, and guesses are marked as guesses.
3. **It leads to a decision.** If no result could change what you do, leave the piece out.

### How the course works

Each module has short lessons and ends with an exercise called **Your turn**. Do the exercises. Reading about an evaluation set teaches you little. Writing case number 17 teaches you a lot.

- **One case runs through everything:** an invented online grocer and its refund requests. You meet it in the next lesson.
- **Then your own feature.** You can use the case for every exercise, but the course is worth more with a feature you really own.
- **Practice files.** Sheets with working formulas and templates to fill in are linked where you need them.
- **Slides.** Every section here has its slides in `AI-Product-Management-Teaching-Deck.pptx`.

The lessons take about five and a half hours. The exercises take longer, and that is where you learn most.

### One rule: no real customer data

Never put real tickets, names, addresses, order numbers or payment details into the practice files, or into a chat assistant that your company hasn't approved. Invent them. An invented ticket about broken eggs teaches the same as a real one, and nobody gets hurt when the file is shared.

> **Remember:** A launch pack turns "it looks good" into five answers that somebody else can check.

### What goes wrong

- **Collecting instead of deciding.** Forty pages that lead to no decision are worse than one page that does.
- **Filling the pack at the end.** The number you need from before the launch can't be measured after it.
- **Seeing a no-go as a failure.** If the evidence says stop, a clear stop is the best result that week.

### Check yourself

Your demo went well, and a director asks: "Can we launch on Monday?" What is the best answer?

- **A.** Yes, because everybody saw that it works
- **B.** No, because AI is always too risky
- **C.** Not yet: we don't know how often it fails, and what happens then
- **D.** Only if the engineers agree

<details><summary>Answer</summary>

**C.** A demo shows one good result. The five questions ask about the rest: value, limits, quality, cost, and a way to stop.

</details>

**Sources**

- [NIST: AI risk management framework, the core functions](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
- [Google SRE book: Reliable product launches at scale](https://sre.google/sre-book/reliable-product-launches/)

<a id="refund-case"></a>

## W3 The refund case

*6 minutes, slides 15 to 21*

An online grocer gets thousands of refund requests a month. Somebody has the idea that AI could answer them. This is the case for the whole course, and all of it is invented: the grocer, its customers and its numbers.

### The grocer

The grocer delivers food in several Indian cities. About 6,000 refund requests arrive each month: milk that is missing, eggs that are broken, orders that come late. Support people read each one, look up the order, check the policy, write a reply and start the refund.

It works, but it is slow and uneven. Half of the tickets take six minutes or less. A few take half an hour or more. And about one reply in eight is wrong: a refund that wasn't due, or one that was refused although it was.

### The rules of the shop

You will need these again and again, so here they are in full.

| Situation | Rule |
|---|---|
| Missing or wrong item | refund, if reported within 48 hours |
| Damaged fresh food | refund, if reported within 24 hours, with a photo |
| More than 60 minutes late | the delivery fee of 49 rupees back |
| Unopened packaged goods | can go back within 7 days |
| More than 500 rupees | a person decides |
| How it is paid | only to the original payment method, within 5 working days |

Health complaints, threats and repeated problems always go to a person.

### One idea, two products

"AI for refunds" can mean two very different things.

![The same ticket, as a copilot and as an agent](../docs/drawings/copilot-or-agent.png)

*The same ticket, as a copilot and as an agent. The numbers show the order:*

1. A customer reports missing milk, 68 rupees.
2. As a **copilot**, the assistant only writes a draft.
3. A person reads it, changes it if needed, and sends it. The person answers for it.
4. Now the same ticket for an **agent**.
5. It calls the refund tool itself. No person has looked at it.
6. And it sends the reply. Faster, but who notices when it is wrong?

- **A copilot** reads the ticket and writes a draft. A support person checks it and presses Send.
- **An agent** reads the ticket, decides, moves the money and sends the reply. People see it afterwards, if at all.

The second saves more time. It can also give away money, or promise something the shop doesn't want to keep, before anybody notices.

That is not a theory. In 2024, a tribunal in Canada ordered **Air Canada** to pay a passenger 812.02 Canadian dollars in damages and fees. The chatbot on its website had described the rules for a discount wrongly. The airline argued that the chatbot was responsible for its own actions. The tribunal didn't accept that: a company answers for everything on its website, whether it comes from a page or from a chatbot.

### What happens in the case

1. The product manager writes a brief and measures today's work.
2. The same person decides which actions the assistant may take alone.
3. **Version 1** is tested on 30 cases. 22 pass, 8 fail.
4. After fixes, **version 2** is tested on three different models.
5. The rollout begins, in small stages, and something goes wrong in week three.
6. The leadership decides on a Friday, with your launch pack in front of them.

Refunds are in rupees. Prices of AI models are in US dollars, because the providers publish them that way.

### The files

Download them now, or one by one when a lesson needs them. Each sheet has an About tab that explains it.

| File | What it is for |
|---|---|
| [Ticket log](../project/templates/ticket-log.xlsx) | 200 tickets, and the baseline |
| [Backlog](../project/templates/backlog.xlsx) | six ideas and their scores |
| [Feature brief](../project/templates/feature-brief.docx) | an empty brief |
| [Autonomy and risk](../project/templates/autonomy-and-risk.xlsx) | actions, levels, controls, tests |
| [Evaluation set](../project/templates/eval-set.xlsx) | 30 cases, labels, rubrics |
| [Three models](../project/templates/three-models.xlsx) | version 2 on three models |
| [Cost per task](../project/templates/cost-per-task.xlsx) | the cost sheet |
| [Launch dashboard](../project/templates/launch-dashboard.xlsx) | four weeks of data |
| [Rollout and rollback](../project/templates/rollout-and-rollback.docx) | stages, gates, trigger |

> **Remember:** The same idea can be a copilot or an agent. Decide which one you mean before you talk about anything else.

### Check yourself

The assistant tells a customer that a refund is due, and that is wrong. Who has to answer for it?

- **A.** The provider of the AI model
- **B.** Nobody, if the page says that AI can make mistakes
- **C.** The shop, as for anything else on its website
- **D.** The customer, who should have read the policy

<details><summary>Answer</summary>

**C.** In the Air Canada case, the tribunal made no difference between a page and a chatbot. Plan as if every reply were signed by the company.

</details>

**Sources**

- [BBC: Airline held liable for its chatbot giving passenger bad advice](https://www.bbc.com/travel/article/20240222-air-canada-chatbot-misinformation-what-travellers-should-know)
- [OWASP: Misinformation (LLM09:2025)](https://genai.owasp.org/llmrisk/llm092025-misinformation/)

---

[Next: module 1 use cases and value →](01-module-1-use-cases-and-value.md)
