# Data Dictionary

The first version uses a simplified UCI Default of Credit Card Clients schema.

| Column | Description |
| --- | --- |
| `client_id` | Unique customer or account identifier. |
| `observation_date` | Synthetic portfolio observation date. Used for monthly trend analysis. |
| `vintage_month` | Year-month derived from `observation_date`, such as `2025-01`. |
| `credit_limit` | Approved credit limit. |
| `gender_code` | Encoded gender from source dataset. |
| `education_code` | Encoded education level from source dataset. |
| `marital_status_code` | Encoded marital status from source dataset. |
| `age` | Customer age. |
| `repayment_status_sep` | Most recent repayment status. Higher values indicate worse repayment behavior. |
| `repayment_status_aug` | Prior month repayment status. |
| `repayment_status_jul` | Earlier repayment status. |
| `bill_amount_sep` | Most recent bill statement amount. |
| `bill_amount_aug` | Prior bill statement amount. |
| `payment_amount_sep` | Most recent payment amount. |
| `payment_amount_aug` | Prior payment amount. |
| `default_flag` | Target variable. `1` means default, `0` means no default. |
| `utilization_rate` | Most recent bill amount divided by credit limit. |
| `recent_delinquency_flag` | `1` if recent repayment status suggests delinquency. |
| `credit_limit_band` | Low, Medium, High, or Very High limit segment. |
| `probability_of_default` | Modelled probability that the client defaults. |
| `risk_band` | Low, Medium, High, or Very High risk segment. |
| `ifrs9_stage` | Simplified IFRS 9 stage: Stage 1, Stage 2, or Stage 3. |
| `exposure_at_default` | Simplified exposure amount used in ECL calculation. |
| `loss_given_default` | Simplified LGD assumption. First version uses 45 percent. |
| `expected_credit_loss` | `PD * LGD * EAD`. |
| `recommended_action` | Business action based on risk band and IFRS 9 stage. |

## Important Note

This project uses simplified analytics logic for learning and portfolio demonstration. Real credit risk models require governance, validation, monitoring, regulatory review, and production controls.
