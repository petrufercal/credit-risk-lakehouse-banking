# Advanced Tooling Plan: dbt, MLflow, Terraform, and KNIME

## Current State

The current working version uses:

- Python for synthetic data generation and local model testing
- Databricks SQL for Bronze, Silver, Gold, scoring, and IFRS 9 ECL tables
- Power BI Service connected to Databricks for dashboarding
- GitHub for documentation and portfolio presentation

The project is intentionally built this way first so the end-to-end pipeline is understandable.

## dbt

dbt has not been used as the active transformation engine yet.

In the next version, dbt can replace or organize the Databricks SQL transformation layer.

Planned dbt models:

```text
stg_credit_card_clients
int_payment_behavior
fct_credit_risk_features
fct_ifrs9_ecl
dim_risk_band
```

Planned dbt tests:

- `client_id` is not null
- `client_id` is unique
- `default_flag` only has values 0 and 1
- `probability_of_default` is between 0 and 1
- `expected_credit_loss` is not negative
- `ifrs9_stage` only contains Stage 1, Stage 2, and Stage 3

How to explain it:

```text
The first version uses Databricks SQL directly. The next version will use dbt to make the SQL transformations modular, tested, documented, and easier to scale.
```

## MLflow

MLflow has not been fully used yet in the Databricks pipeline.

In the next version, MLflow can track:

- Logistic Regression model run
- AUC, precision, recall
- model parameters
- model artifact
- comparison with future models

How to explain it:

```text
The first version has a simple scoring layer. A later version will track the Probability of Default model with MLflow to show model governance and reproducibility.
```

## Terraform

Terraform is currently demonstrative only.

In a real enterprise Databricks environment, Terraform could provision:

- workspace folders
- SQL warehouses
- jobs
- permissions
- notebooks
- Unity Catalog objects

Databricks Free Edition may not support the full enterprise provisioning workflow, so the Terraform folder is included as a concept and portfolio signal.

How to explain it:

```text
Terraform is included to show infrastructure-as-code awareness. In a production banking environment, it would help make Databricks resources reproducible and auditable.
```

## KNIME

KNIME is planned as a visual data validation and reconciliation workflow.

It can validate the final Power BI table by checking:

- missing `client_id`
- duplicate `client_id`
- invalid probability values
- negative ECL
- invalid IFRS 9 stage values
- invalid risk band values

How to explain it:

```text
KNIME can be used as a business-friendly validation layer before the final dataset is consumed by Power BI.
```

## Recommended Order

1. Finish GitHub documentation and Power BI screenshot.
2. Add dbt models and tests.
3. Add MLflow tracking for the PD model.
4. Add KNIME validation screenshots.
5. Keep Terraform as demonstrative unless a full Databricks workspace setup is available.
