# E-commerce Customer Analysis

## Business question
Who are the most valuable customers, and who has stopped buying?

## Data and tools
Online Retail II (UCI), 1,067,371 rows. Python and Snowflake SQL.

## Method
Data cleaning, RFM scoring with NTILE, historical customer value, 90-day churn rule.

## Results
| Segment | Customers | Avg value (GBP) | Churn % |
|---|---|---|---|
| Champions | 1427 | 8558.68 | 0.0 |
| Regular | 2105 | 1574.05 | 53.9 |
| At Risk | 399 | 2976.85 | 100.0 |
| New/Recent | 491 | 855.68 | 0.0 |
| Lost | 1456 | 418.21 | 100.0 |

Champions are about 24% of customers and 69% of revenue.
About 51% of customers made no purchase in the last 90 days of the data.

## Suggested actions (not tested)
Reward Champions, send At Risk customers a win-back offer, encourage a second order from New customers.