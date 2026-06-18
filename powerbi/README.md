# Power BI Service Guide

This project uses Power BI Service in the browser, which works well for a Mac-based portfolio workflow.

## Input Dataset

Use the final scored export:

```text
credit_risk_scored_sample.csv
```

or, after Databricks is ready:

```text
workspace.default.gold_powerbi_dashboard
```

exported as CSV or Excel.

## Browser Workflow

1. Open Power BI Service: `app.powerbi.com`
2. Go to `My workspace`.
3. Upload the final CSV or Excel file.
4. Create a semantic model.
5. Create a report from the semantic model.
6. Build the pages below.
7. Save screenshots in `powerbi/screenshots/`.

## Page 1: Executive Overview

Purpose: give management a quick portfolio view.

Recommended visuals:

- Card: Total Clients
- Card: Total Exposure
- Card: Total Expected Credit Loss
- Card: Average PD
- Card: Default Rate
- Line chart: Expected Credit Loss by Vintage Month
- Bar chart: Exposure by Risk Band
- Donut chart: Clients by IFRS 9 Stage

Recommended fields:

- `client_id`
- `vintage_month`
- `exposure_at_default`
- `expected_credit_loss`
- `probability_of_default`
- `default_flag`
- `risk_band`
- `ifrs9_stage`

## Page 2: Risk Segmentation

Purpose: show where portfolio risk is concentrated.

Recommended visuals:

- Bar chart: Default Rate by Risk Band
- Bar chart: Expected Credit Loss by Risk Band
- Column chart: Clients by Credit Limit Band
- Scatter chart: Utilization Rate vs Probability of Default
- Table: Top risky clients

Recommended fields:

- `risk_band`
- `credit_limit_band`
- `default_flag`
- `expected_credit_loss`
- `utilization_rate`
- `probability_of_default`
- `client_id`

## Page 3: IFRS 9 Expected Credit Loss

Purpose: explain provisioning-style outputs.

Recommended visuals:

- Card: Stage 1 ECL
- Card: Stage 2 ECL
- Card: Stage 3 ECL
- Bar chart: ECL by IFRS 9 Stage
- Table: Stage, Clients, Exposure, Average PD, ECL

Recommended fields:

- `ifrs9_stage`
- `expected_credit_loss`
- `exposure_at_default`
- `probability_of_default`

## Page 4: Management Actions

Purpose: translate risk outputs into business actions.

Recommended visuals:

- Table: client_id, risk_band, probability_of_default, expected_credit_loss, recommended_action
- Bar chart: Clients by Recommended Action
- Bar chart: ECL by Recommended Action
- Slicer: risk_band
- Slicer: ifrs9_stage

Recommended action logic:

```text
Low Risk -> Approve
Medium Risk -> Approve with standard limit
High Risk -> Manual review
Very High Risk -> Reject or reduce exposure
```

## Screenshots

After the report is ready, save screenshots here:

```text
powerbi/screenshots/
```

Recommended screenshot names:

```text
01_executive_overview.png
02_risk_segmentation.png
03_ifrs9_ecl.png
04_management_actions.png
```
