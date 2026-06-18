-- Placeholder scored portfolio.
-- Later, replace the heuristic PD with model output from Python or MLflow.

DROP TABLE IF EXISTS workspace.default.gold_credit_risk_scored;

CREATE TABLE workspace.default.gold_credit_risk_scored AS
WITH base AS (
    SELECT
        *,
        LEAST(
            GREATEST(
                0.03
                + CASE WHEN recent_delinquency_flag = 1 THEN 0.12 ELSE 0 END
                + CASE WHEN utilization_rate >= 0.90 THEN 0.10 ELSE 0 END
                + CASE WHEN utilization_rate >= 0.60 AND utilization_rate < 0.90 THEN 0.05 ELSE 0 END
                + CASE WHEN credit_limit_band = 'Low' THEN 0.03 ELSE 0 END,
                0.01
            ),
            0.85
        ) AS probability_of_default
    FROM workspace.default.gold_credit_risk_features
),
banded AS (
    SELECT
        *,
        CASE
            WHEN probability_of_default < 0.05 THEN 'Low'
            WHEN probability_of_default < 0.15 THEN 'Medium'
            WHEN probability_of_default < 0.30 THEN 'High'
            ELSE 'Very High'
        END AS risk_band
    FROM base
)
SELECT * FROM banded;
