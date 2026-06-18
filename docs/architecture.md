# Architecture

## Overview

The project follows a lakehouse-style architecture with Bronze, Silver, and Gold layers.

```mermaid
flowchart LR
    A["Raw CSV or Excel"] --> B["Bronze: raw credit data"]
    B --> C["Silver: cleaned client records"]
    C --> D["Gold: credit risk features"]
    D --> E["Python PD model"]
    E --> F["Scored portfolio"]
    F --> G["IFRS 9 ECL table"]
    G --> H["KNIME validation/export"]
    H --> I["Power BI Service dashboard"]
```

## Bronze Layer

The Bronze layer stores raw or lightly standardized input data. It should preserve source values as much as possible.

Target table:

```text
workspace.default.bronze_credit_card_default
```

## Silver Layer

The Silver layer cleans column names, casts data types, handles missing values, and keeps one record per client.

Target table:

```text
workspace.default.silver_credit_card_clients
```

## Gold Layer

The Gold layer creates business-ready risk features and reporting outputs.

Target tables:

```text
workspace.default.gold_credit_risk_features
workspace.default.gold_credit_risk_scored
workspace.default.gold_ifrs9_ecl
workspace.default.gold_powerbi_dashboard
```

## Model Layer

The first model is Logistic Regression because it is explainable and appropriate for a beginner-friendly credit risk project.

Future versions can compare Logistic Regression with Random Forest, XGBoost, or LightGBM.

## Reporting Layer

Power BI Service is used in the browser so the project can be built on Mac without Power BI Desktop.
