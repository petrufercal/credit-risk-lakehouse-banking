# Starter DAX Measures

Use these starter measures in Power BI Service.

## Total Clients

```DAX
Total Clients =
DISTINCTCOUNT('credit_risk_scored_sample'[client_id])
```

## Total Exposure

```DAX
Total Exposure =
SUM('credit_risk_scored_sample'[exposure_at_default])
```

## Total Expected Credit Loss

```DAX
Total Expected Credit Loss =
SUM('credit_risk_scored_sample'[expected_credit_loss])
```

## Average PD

```DAX
Average PD =
AVERAGE('credit_risk_scored_sample'[probability_of_default])
```

## Default Rate

```DAX
Default Rate =
DIVIDE(
    SUM('credit_risk_scored_sample'[default_flag]),
    COUNTROWS('credit_risk_scored_sample')
)
```

## Stage 1 ECL

```DAX
Stage 1 ECL =
CALCULATE(
    [Total Expected Credit Loss],
    'credit_risk_scored_sample'[ifrs9_stage] = "Stage 1"
)
```

## Stage 2 ECL

```DAX
Stage 2 ECL =
CALCULATE(
    [Total Expected Credit Loss],
    'credit_risk_scored_sample'[ifrs9_stage] = "Stage 2"
)
```

## Stage 3 ECL

```DAX
Stage 3 ECL =
CALCULATE(
    [Total Expected Credit Loss],
    'credit_risk_scored_sample'[ifrs9_stage] = "Stage 3"
)
```

## High Risk Clients

```DAX
High Risk Clients =
CALCULATE(
    DISTINCTCOUNT('credit_risk_scored_sample'[client_id]),
    'credit_risk_scored_sample'[risk_band] IN {"High", "Very High"}
)
```
