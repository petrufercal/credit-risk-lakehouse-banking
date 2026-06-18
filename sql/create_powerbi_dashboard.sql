-- Final Power BI export table.
-- This table contains only fields needed for dashboarding and portfolio review.

CREATE OR REPLACE TABLE workspace.default.gold_powerbi_dashboard
USING DELTA
AS
SELECT
    client_id,
    credit_limit,
    gender_code,
    education_code,
    marital_status_code,
    age,
    default_flag,
    probability_of_default,
    risk_band,
    ifrs9_stage,
    exposure_at_default,
    loss_given_default,
    expected_credit_loss,
    utilization_rate,
    recent_delinquency_flag,
    credit_limit_band,
    recommended_action
FROM workspace.default.gold_ifrs9_ecl;
