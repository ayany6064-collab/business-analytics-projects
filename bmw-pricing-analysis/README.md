# BMW Pricing and Demand Analysis

## Business question
Does price affect sales volume, and which vehicle classes and regions sell most?

## Data
50,000 records, 11 columns (2010-2024). Public copy from
[mirjamol-data/BMW-Sales-Data-Analysis](https://github.com/mirjamol-data/BMW-Sales-Data-Analysis).
The script downloads it, so it is not stored here.

## Method
Data quality checks, vehicle class grouping, charts, log-log regression per class.

## Results
- SUVs had the highest volume (about 36%), helped by having the most models.
- The six regions were nearly equal.
- Price elasticity was close to zero and not significant in every class.

![Sales by class](images/sales_by_class.png)
![Sales by region](images/sales_by_region.png)

## Recommendation
Do not change prices based on this data. Collect real monthly price, discount and sales data first.

## Limitations
The data may be synthetic and has no cost, discount or competitor information.

## Run
From the main folder: `python bmw-pricing-analysis/analysis.py`
