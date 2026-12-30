# What will age

Everything here was right on **29 December 2026**. Check it every three months (next in March 2027), and before you record a video.

| What | Where | Source to open |
|---|---|---|
| Prices of Claude Sonnet 5.6 (2.00 in, 10.00 out, stored 0.10 dollars per million tokens), Haiku 5.5 (0.10, 0.50) and Opus 5.6 (4.00, 20.00) | `project/data/prices.csv`, chapter 4, the capstone, guide 4, the teaching deck, the sheets for module 4 | platform.claude.com, Pricing |
| Is there a newer model in each size? | the same | the same page |
| Stored context is kept for 5 minutes by default | section 4.2 | platform.claude.com, Prompt caching |
| Batches cost half | section 4.5 | platform.claude.com, Batch processing |
| India: main duties of the data protection rules from 14 May 2027 | section 5.5 | the source linked there |
| EU: say that it is AI since 2 August 2026; high-risk systems from 2 December 2027; AI in regulated products from 2 August 2028 | section 5.5 | the sources linked there |
| Advice on evaluation: 100 or more read outputs, 100 or more labels for a judge | chapter 3 and section 5.4 | hamel.dev, a page that is still being changed |
| Names and numbers of the OWASP lists | chapter 2 | genai.owasp.org |
| Dates of the invented case (January to March 2027) | brief, criterion, memo, recommendation | our own choice. They will look old from the middle of 2027 |

After a change of prices: change `project/data/prices.csv`, run the tests, and correct the numbers in the texts. `tests/test_tool.py` fails on purpose if a price has changed, so that nobody forgets the texts.
