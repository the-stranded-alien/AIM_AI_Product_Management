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
