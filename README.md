# Credit Risk Lakehouse & IFRS 9 Portfolio Analytics

End-to-end banking data analytics portfolio project using SQL, Python, Databricks, Delta Lake concepts, MLflow, dbt-style data tests, KNIME, Power BI Service, GitHub, and a demonstrative Terraform folder.

This project is designed for banking and financial services screening. It shows how raw credit data can become clean risk features, a Probability of Default model, IFRS 9-style Expected Credit Loss outputs, and a management dashboard.

## Business Problem

Banks need to understand credit portfolio quality, detect higher-risk customers, estimate expected credit losses, and explain risk drivers to business stakeholders. A strong analytics solution should connect raw data, data quality, model output, risk segmentation, and management reporting.

## Solution Overview

This repository builds a beginner-friendly credit risk lakehouse:

- ingest a public or synthetic credit default dataset
- create Bronze, Silver, and Gold tables
- engineer banking risk features
- train an explainable Probability of Default model
- calculate simplified IFRS 9 Expected Credit Loss
- validate outputs with Python and KNIME-style checks
- export a Power BI-ready dataset
- document the business story for recruiters and hiring managers

## Target Architecture

```text
Raw CSV or Excel dataset
  -> Databricks Bronze table
  -> Databricks Silver cleaned table
  -> Databricks Gold risk features
  -> Python Probability of Default model
  -> IFRS 9 Expected Credit Loss table
  -> KNIME validation and export workflow
  -> Power BI Service dashboard
  -> GitHub documentation and screenshots
```

## Tools Used

- Python: modelling, data quality, scoring
- SQL: Databricks transformations and portfolio analytics
- PySpark: Databricks ingestion and scalable transformations
- Databricks: lakehouse workspace and Delta tables
- Delta Lake: Bronze, Silver, Gold table design
- MLflow: planned model tracking
- dbt: planned data tests, lineage, and documentation
- KNIME: visual data quality and export workflow
- Power BI Service: browser-based dashboard on Mac
- Terraform: demonstrative enterprise Databricks deployment concept
- GitHub: portfolio repository and project documentation

## Repository Structure

```text
credit-risk-lakehouse-banking/
├── README.md
├── requirements.txt
├── AGENTS.md
├── docs/
├── data/
│   └── sample/
├── notebooks/
├── sql/
├── src/
├── dbt/
├── knime/
├── terraform/
├── powerbi/
├── assets/
└── .github/workflows/
```

## Starter Dataset

The first version uses a synthetic dataset based on the UCI Default of Credit Card Clients schema because it is simple enough for a first banking analytics project.

The recommended file for Databricks upload is:

```text
data/sample/credit_card_default_1y_3650.csv
```

It contains 3,650 synthetic rows: 10 records per day across the full year 2025. This makes the project better for Databricks and Power BI because we can analyze portfolio risk by month.

The smaller file `data/sample/credit_card_default_sample.csv` is kept only as a tiny learning sample.

Do not upload private company data, customer data, credentials, or large raw datasets to this repository.

## How To Run Locally

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/train_model.py
```

The training script reads:

```text
data/sample/credit_card_default_1y_3650.csv
```

and writes:

```text
data/sample/credit_risk_scored_sample.csv
```

## Databricks Workflow

Use the scripts in `notebooks/` and `sql/` inside Databricks Free Edition:

1. Upload the public UCI credit card default dataset or use a small sample.
2. Create `workspace.default.bronze_credit_card_default`.
3. Create `workspace.default.silver_credit_card_clients`.
4. Create `workspace.default.gold_credit_risk_features`.
5. Train or import model scores into `workspace.default.gold_credit_risk_scored`.
6. Create `workspace.default.gold_ifrs9_ecl`.
7. Export `workspace.default.gold_powerbi_dashboard` for Power BI Service.

## Power BI Service

This project is designed for a Mac workflow. Power BI Desktop is not required for the first version. Use Power BI Service in the browser:

- connect directly to the Databricks SQL Warehouse or upload the final CSV/Excel file
- create a semantic model
- build report pages for Executive Overview, Risk Segmentation, IFRS 9 ECL, and Management Actions
- save screenshots in `powerbi/screenshots/`

### Executive Overview Dashboard

The first Power BI page connects to the Databricks table:

```text
workspace.default.gold_powerbi_dashboard
```

It summarizes total clients, total exposure, expected credit loss, average Probability of Default, default rate, IFRS 9 stage distribution, expected credit loss by risk band, and monthly ECL trend.

![Executive Overview](powerbi/screenshots/01_executive_overview.png)

## KNIME Role

KNIME is used as a visual validation and reconciliation layer. It should read the final scored dataset, check quality rules, split valid and error records, and create a Power BI-ready export plus a control summary.

## dbt, MLflow, and Terraform

These tools are included as learning and screening signals:

- dbt: planned Silver-to-Gold transformations, tests, documentation, and lineage
- MLflow: planned experiment tracking for model training
- Terraform: demonstrative enterprise Databricks provisioning concept

The base project works first through Python, Databricks SQL, and Power BI. Advanced tooling can be added after the pipeline is understandable.

## Expected Outputs

- clear GitHub README and documentation
- Databricks Bronze, Silver, and Gold SQL scripts
- local Python Probability of Default model
- IFRS 9-style Expected Credit Loss calculation
- Power BI-ready export dataset
- Power BI Service dashboard screenshots
- KNIME workflow explanation and screenshots
- recruiter-friendly screening pitch

## Banking Relevance

This project demonstrates practical banking analytics work:

- portfolio monitoring
- default risk modelling
- exposure and expected loss calculation
- risk band segmentation
- monthly portfolio trends
- data quality controls
- management reporting
- explainable model outputs

## Project Roadmap

1. Create the repository structure and starter files.
2. Run the local Python model on synthetic sample data.
3. Recreate the SQL pipeline in Databricks.
4. Export the final dashboard dataset.
5. Build the Power BI Service report.
6. Add KNIME validation screenshots.
7. Add dbt models and tests.
8. Add MLflow experiment tracking screenshots.
9. Polish the README and CV bullets.

## CV Bullet Examples

- Built an end-to-end credit risk analytics lakehouse using SQL, Python, Databricks concepts, and Power BI Service.
- Designed Bronze, Silver, and Gold data layers for credit card default analytics and portfolio risk reporting.
- Trained an explainable Logistic Regression Probability of Default model and created risk bands for management actions.
- Calculated simplified IFRS 9 Expected Credit Loss using PD, LGD, and EAD logic.
- Created a Power BI dashboard for exposure, default risk, IFRS 9 stages, and recommended business actions.

## Safety Notes

Do not commit:

- passwords
- tokens
- credentials
- `.env` files
- private company data
- real customer data
- large raw datasets
- personal data

Keep this project public-data-only and portfolio-safe.
