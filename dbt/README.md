# dbt Plan

dbt is planned as the transformation, testing, documentation, and lineage layer for the project.

The base pipeline can work without dbt first. Add dbt after the Databricks SQL logic is clear.

## How dbt Fits

dbt should handle:

- Silver-to-Gold transformations
- repeatable SQL models
- data tests
- documentation
- lineage

## Planned Models

```text
models/
├── staging/
│   └── stg_credit_card_clients.sql
├── intermediate/
│   └── int_payment_behavior.sql
└── marts/
    ├── fct_credit_risk_features.sql
    ├── fct_ifrs9_ecl.sql
    └── dim_risk_band.sql
```

## Planned Tests

- `client_id` not null
- `client_id` unique
- `probability_of_default` between 0 and 1
- `expected_credit_loss` not negative
- `exposure_at_default` not negative
- `default_flag` accepted values 0 and 1
- `ifrs9_stage` accepted values Stage 1, Stage 2, Stage 3

## Example dbt Test Thinking

Data quality rules are important in banking because the dashboard and risk calculations are only credible if the underlying records are complete and valid.

For screening, dbt shows that this project is not just a notebook. It has production-style thinking around transformations, tests, and documentation.

## Later Setup

Later, add:

```text
dbt_project.yml
profiles.yml example
models/
tests/
docs/
```

Do not commit real credentials or a real `profiles.yml` with tokens.
