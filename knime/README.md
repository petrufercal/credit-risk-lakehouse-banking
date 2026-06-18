# KNIME Workflow Plan

KNIME is used as a visual data quality, reconciliation, and export workflow for the final credit risk dataset.

This is useful for banking screening because it shows that the project is not only code-based. It also includes a business-friendly validation workflow.

## Input

The workflow should read the final scored file:

```text
credit_risk_scored_sample.csv
```

or the exported Databricks file:

```text
gold_powerbi_dashboard.csv
```

## Workflow Goals

The KNIME workflow should:

- read final credit risk CSV or Excel
- validate data quality rules
- check missing `client_id`
- check duplicate `client_id`
- check `probability_of_default` between 0 and 1
- check `expected_credit_loss >= 0`
- check `exposure_at_default >= 0`
- check allowed `risk_band` values
- check allowed `ifrs9_stage` values
- split valid and error records
- generate a Power BI-ready file
- generate a data quality error report
- generate a control summary

## Recommended Node-by-Node Workflow

1. CSV Reader or Excel Reader
2. Column Filter
3. Missing Value
4. Duplicate Row Filter
5. Rule Engine for probability and ECL checks
6. Rule Engine for allowed risk bands
7. Rule Engine for allowed IFRS 9 stages
8. Row Splitter for valid and error records
9. GroupBy for control totals
10. Excel Writer for error report
11. CSV Writer for Power BI-ready output

## Output Files

Recommended outputs:

```text
powerbi_ready_credit_risk.csv
data_quality_errors.xlsx
control_summary.xlsx
```

Do not commit large outputs. Use screenshots in:

```text
knime/workflow_screenshots/
```

## README Description

Suggested portfolio wording:

> KNIME is used as a visual validation and reconciliation layer. It checks final model outputs and IFRS 9 fields before the dataset is loaded into Power BI Service.
