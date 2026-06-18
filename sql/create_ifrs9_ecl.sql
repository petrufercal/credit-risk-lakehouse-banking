-- IFRS 9-style Expected Credit Loss calculation.
-- This is simplified for portfolio learning and screening.

DROP TABLE IF EXISTS workspace.default.gold_ifrs9_ecl;

CREATE TABLE workspace.default.gold_ifrs9_ecl AS
WITH ecl_base AS (
    SELECT
        *,
        GREATEST(COALESCE(credit_limit, 0) * COALESCE(utilization_rate, 0), 0) AS exposure_at_default,
        0.45 AS loss_given_default
    FROM workspace.default.gold_credit_risk_scored
),
staged AS (
    SELECT
        *,
        CASE
            WHEN default_flag = 1 OR max_recent_repayment_status >= 3 THEN 'Stage 3'
            WHEN probability_of_default >= 0.20
              OR recent_delinquency_flag = 1
              OR max_recent_repayment_status >= 1
            THEN 'Stage 2'
            ELSE 'Stage 1'
        END AS ifrs9_stage
    FROM ecl_base
)
SELECT
    *,
    probability_of_default * loss_given_default * exposure_at_default AS expected_credit_loss,
    CASE
        WHEN ifrs9_stage = 'Stage 3' OR risk_band = 'Very High' THEN 'Reject or reduce exposure'
        WHEN risk_band = 'High' THEN 'Manual review'
        WHEN risk_band = 'Medium' THEN 'Approve with standard limit'
        ELSE 'Approve'
    END AS recommended_action
FROM staged;
