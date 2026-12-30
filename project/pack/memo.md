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
