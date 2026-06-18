# Model Card

## Model

Probability of Default model using Logistic Regression.

## Intended Use

This model is used for portfolio analytics and learning. It is not intended for real credit decisions.

## Target

`default_flag`

- `1`: default
- `0`: no default

## Features

Initial features:

- `credit_limit`
- `age`
- repayment status columns
- bill amount columns
- payment amount columns
- `utilization_rate`
- `recent_delinquency_flag`

## Metrics

The first version reports:

- AUC
- precision
- recall
- classification report

## Explainability

Logistic Regression is used first because it is easier to explain than more complex models. Future versions can compare model performance with tree-based models.

## Limitations

- Synthetic sample data is tiny and only supports code testing.
- Public datasets may not represent current bank portfolios.
- IFRS 9 logic is simplified.
- Model output should not be used for production decisions.

## Governance Notes

A production banking model would need:

- model validation
- fairness and bias review
- data lineage
- access controls
- monitoring
- drift checks
- approval workflows
- audit documentation
