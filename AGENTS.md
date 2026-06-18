# AGENTS.md

## Project Context

This repository is a portfolio project for banking and financial services screening.

The goal is to demonstrate:

- SQL analytics
- Python modelling
- Databricks lakehouse concepts
- Bronze, Silver, and Gold architecture
- dbt-style transformations and tests
- MLflow model tracking
- Power BI Service dashboarding
- KNIME workflow automation
- Terraform infrastructure-as-code awareness
- GitHub documentation

## Business Domain

The project focuses on credit risk analytics:

- Probability of Default
- credit portfolio monitoring
- IFRS 9-style Expected Credit Loss
- risk segmentation
- management reporting
- data quality controls

## User Context

The user is learning GitHub, Codex, Databricks, dbt, Terraform, MLflow, KNIME, and Power BI Service.

When making changes:

1. Explain what files changed.
2. Explain why they changed.
3. Explain how to run or test them.
4. Recommend the next practical step.

Avoid assuming advanced software engineering knowledge. Use simple but professional patterns.

## Technical Rules

Do not commit:

- passwords
- tokens
- credentials
- company data
- real customer data
- large datasets
- `.env` files
- raw private CSV/XLSX files

Keep code beginner-friendly.
Use clear file names.
Use comments where helpful.
Prefer readable SQL over clever SQL.
Prefer explainable ML models first, especially Logistic Regression.

## Preferred Architecture

```text
Raw dataset
  -> Databricks Bronze
  -> Databricks Silver
  -> Databricks Gold
  -> Python PD model
  -> IFRS 9 ECL calculation
  -> KNIME validation/export
  -> Power BI Service dashboard
```

## Tools

Main:

- Python
- SQL
- Databricks
- Power BI Service
- GitHub

Advanced:

- dbt
- MLflow
- KNIME
- Terraform
- GitHub Actions

## Project Priority

Priority 1: Working end-to-end project.

Priority 2: Good README and screening story.

Priority 3: Clean folder structure.

Priority 4: Advanced tooling.

Do not make the project unnecessarily complex before the base pipeline works.

## Communication Style

When making changes, explain:

1. What files changed.
2. Why they changed.
3. How to run/test them.
4. What the next recommended step is.
