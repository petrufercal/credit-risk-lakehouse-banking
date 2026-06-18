# Business Case

## Problem

A bank needs a reliable way to monitor credit portfolio risk, identify higher-risk customers, and estimate expected credit losses. The business team wants a clear dashboard, not just a model score.

## Business Questions

- What is the total credit exposure in the portfolio?
- What share of customers are high risk?
- Which risk bands create the most expected loss?
- Which customers should be reviewed manually?
- How much Expected Credit Loss comes from each IFRS 9 stage?
- Are the model outputs complete, valid, and ready for reporting?

## Proposed Solution

Build an end-to-end credit risk analytics pipeline:

1. Ingest credit default data into a Bronze table.
2. Clean and standardize the data into a Silver table.
3. Create risk features in a Gold table.
4. Train a Logistic Regression model for Probability of Default.
5. Calculate simplified IFRS 9 Expected Credit Loss.
6. Validate outputs with data quality checks.
7. Export a Power BI-ready dataset.
8. Build a browser-based Power BI Service dashboard.

## Business Value

The project gives risk, finance, and management teams a practical view of portfolio quality. It connects technical work to banking decisions such as approval, manual review, exposure reduction, and collections prioritization.

## Scope

This is a portfolio project. It uses public or synthetic data only and simplifies real bank processes. It is not a production credit decision system.
