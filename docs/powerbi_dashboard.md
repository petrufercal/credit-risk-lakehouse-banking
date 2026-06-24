# Power BI Dashboard Documentation

## Current Dashboard

The first Power BI report page is the Executive Overview.

It connects directly to this Databricks table:

```text
workspace.default.gold_powerbi_dashboard
```

Screenshot:

![Executive Overview](../powerbi/screenshots/01_executive_overview.png)

## What The Page Shows

The Executive Overview is designed for a recruiter, hiring manager, or business stakeholder who wants to understand the portfolio quickly.

It includes:

- total number of clients
- total exposure at default
- total expected credit loss
- average probability of default
- default rate
- client distribution by IFRS 9 stage
- expected credit loss by risk band
- monthly expected credit loss trend

## Business Interpretation

The dashboard shows that the highest expected credit loss is concentrated in higher-risk clients. This is useful for banking teams because it connects customer-level credit risk to portfolio-level management reporting.

The main business story is:

```text
Databricks creates the final risk analytics table.
Power BI reads that table.
The dashboard turns credit risk calculations into management insight.
```

## Suggested Future Improvements

Later dashboard pages can include:

- IFRS 9 Expected Credit Loss detail page
- risk segmentation page
- monthly trends page
- management actions page
- data quality validation page

For the first portfolio version, one clean Executive Overview page is enough.
