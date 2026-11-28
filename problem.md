# payments-pandas-analysis

## Problem

I am analysing one month of payment transactions for a subscription / billing business. The person who asks the questions is the **Finance Manager**. I use synthetic data (about 50,000 rows) because real customer phone numbers and amounts do not belong in a public repo.

These are the questions I want to answer, and what each answer changes:

| # | My question | What it changes |
| --- | --- | --- |
| Q1 | Which plan or service earns the most revenue, and on which days? | The Finance Manager promotes the top plans and reviews or reprices the weakest ones. |
| Q2 | What is the payment failure rate, and why is it at that value (by channel, hour and error code)? | The payments lead contacts the provider or fixes the checkout step for the channel, hour or error code that fails most. |
| Q3a | What are the peak hours? | I schedule maintenance outside peak hours and put support staff on during them. |
| Q3b | How much revenue does each payment channel bring? | The product team improves checkout for the channel that earns the most first. |
| Q3c | Which customers are repeat customers, and which have stopped paying? | Customer success sends reminders to customers with no successful payment in the last 30 days. |

## Requirements

What I need, what I must produce, and what I will not do for each question:

| Question | I need these columns | I must produce | I will not do |
| --- | --- | --- | --- |
| Q1 | `amount`, `status`, `product`, `timestamp` | Revenue (successful payments only) per product and per weekday | Forecast future revenue |
| Q2 | `status`, `channel`, `error_code`, `timestamp` | The overall failure rate, and the rate by channel, by hour and by error code | Fix the failures or predict which payment will fail |
| Q3a | `timestamp`, `status` | A chart of transactions per hour of day | Explain why people pay at those hours |
| Q3b | `amount`, `channel`, `status` | Revenue per channel, sorted | Compare fees between channels |
| Q3c | `customer_id`, `timestamp`, `status` | The share of customers with 2 or more successful payments, and the list of customers with none in the last 30 days | Predict churn with machine learning |

The dataset has these columns: `transaction_id`, `timestamp`, `customer_id`, `product`, `channel`, `amount`, `status` (success or failed), `error_code` (empty when the payment succeeded).

The generator will plant these problems on purpose, so my cleaning has something to fix: duplicate `transaction_id`, missing `channel`, an amount stored as text, timestamps in two formats, and failed rows that carry an amount.

## Pieces

Each file has one responsibility.

```
payments-pandas-analysis/
  README.md          the result in the first three lines, then how to run it
  PLAN.md            this file
  pyproject.toml     pandas, matplotlib; dev extras: pytest
  src/payments/
    generate.py      makes the synthetic CSV and documents the patterns it plants
    load.py          reads the CSV into a DataFrame with the right types
    clean.py         fixes duplicates, missing values, text amounts and timestamps
    metrics.py       one function per question
    report.py        builds the charts and the summary
  tests/
    test_clean.py    tiny hand-made DataFrames
    test_metrics.py  tiny DataFrames with answers I computed by hand
  data/              the generated CSV
  report.md          my findings in plain language, with figures
```

## Build order

I build the things that other things depend on first.

1. Project setup: folder, `pyproject.toml`, virtual environment, first commit.
2. `generate.py`: nothing else can be tested without data. I plant known patterns (for example, one channel fails more at night) so I can check that my analysis finds them.
3. `load.py`: read the file and check the types.
4. `clean.py`: fix the planted problems, tests first.
5. `metrics.py`: one question at a time, in this order: Q1, Q2, Q3b, Q3a, Q3c.
6. `report.py` and `report.md`: the charts and a plain-language summary.
7. README, then push to GitHub.

## How I will know each piece works

I write the test before the code.

| Piece | My check |
| --- | --- |
| `generate.py` | The same seed gives the same file, and the row count and columns are as expected. |
| `clean.py` | A tiny DataFrame with 1 duplicate, 1 missing channel and 1 text amount comes out clean. |
| each metric | A 6-row DataFrame with an answer I worked out by hand, for example 2 failed out of 6 gives 0.333. |
| the whole analysis | It rediscovers the patterns I planted in `generate.py`. |
