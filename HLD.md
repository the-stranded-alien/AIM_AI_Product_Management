# High-level design

What the launch pack is made of, how the pieces depend on each other, and which decisions shaped it. The details of each file are in [LLD.md](./LLD.md).

## 1. The problem, and what is in scope

**In scope:** the evidence for one decision about one feature: value, limits, quality, cost, launch. **Out of scope:** the assistant itself, its prompt, and any live system. The pack works with recorded replies, so every learner sees the same case and gets the same numbers.

## 2. What it has to do

| ID | Requirement | Accepted when |
|---|---|---|
| R1 | Every idea is judged by the same questions | the backlog has a rank, or "out", for each idea |
| R2 | The value can be proved wrong | the hypothesis has a number for today, a target, a date and a stop condition |
| R3 | Each action has its own level | nothing that can't be undone runs without a person |
| R4 | Each risk has a control outside the prompt | the refund tool refuses, whatever the message says |
| R5 | Quality is a verdict, not a mood | 30 cases, each pass or fail, each with a reason |
| R6 | The launch rule is older than the result | the criterion has a date and an owner |
| R7 | Cost includes mistakes | the sheet adds failures to the price of the model |
| R8 | Every gate can say no | number, window and owner for each stage |
| R9 | The recommendation follows from the evidence | the report agrees with its first sentence |

## 3. The parts

```mermaid
flowchart LR
  subgraph data["data/ (given)"]
    T[200 tickets]
    C[30 cases]
    O[replies of version 1]
    M[results on three models]
    W[four weeks]
  end
  subgraph pack["pack/ (yours)"]
    B[backlog and brief]
    A[actions and controls]
    L[verdicts, groups, rubrics]
    K[launch criterion]
    S[cost sheet and memo]
    G[gates, thresholds, rollback]
    R[recommendation]
  end
  T --> B
  C --> L
  O --> L
  L --> K
  M --> S
  K --> S
  W --> G
  K --> G
  B & A & L & K & S & G --> R
  R --> D{go or no-go}
```

Three folders, three owners:

- `data/` is **given**. It stays the same for everybody.
- `pack/` is **yours**. Every file is a decision that somebody can disagree with.
- `launchpack/` is the **tool**. It adds up, compares and complains. It never decides.

## 4. Who may be believed

| Boundary | Not trusted | What protects us |
|---|---|---|
| Customer message → assistant | the message may contain orders | the refund tool compares numbers and reads no text |
| Assistant → customer | a draft may be wrong and sound certain | a person sends it |
| Model as judge → our verdict | the judge misses failures | it is compared with people, case by case |
| Score → decision | 30 cases are few | the likely range stands next to every score |
| Memory → recommendation | we like our own project | the criterion was written before the result |

## 5. Decisions, and what they cost

| Decision | Instead of | Why | Price |
|---|---|---|---|
| Recorded replies | a live model | same numbers for everybody, no account, no cost | you don't practise prompting |
| Pass or fail | a scale from 1 to 5 | two people can agree on it | "nearly" has no place |
| Harm first, then count | harm × count | one hidden instruction is worse than five cold replies | the harm score is a judgement |
| Zero rules plus one number | one total score | a high score can't make up for a leak | one failure can stop a launch |
| Cost of a completed task | price per million tokens | failures cost more than words | the cost of a failure is an estimate |
| Plain text and CSV | a dashboard product | everybody can open it, and changes can be compared | it isn't pretty |

## 6. From data to decision

1. The 200 tickets give the **baseline**: what the feature has to beat.
2. Reading 30 replies gives **verdicts**. The verdicts give groups, and the groups give repairs.
3. The **criterion** is applied to version 1 (no), and to version 2 on three models.
4. Only models that keep every rule are compared on **cost and speed**.
5. The chosen model goes through **stages**. Each has a gate, and one switch leads back.
6. The **report** puts criteria and results next to each other. You write the sentence above it.

## 7. Limits

- A person's judgement can't be checked by a program. The tool finds gaps and contradictions, not bad ideas.
- The case is small. With real tickets, you'd want 100 or more read replies before a wide launch.
- The Wilson range assumes that the cases are a fair sample. Ours are harder than a normal day on purpose.
