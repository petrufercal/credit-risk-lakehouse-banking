-- Gold table: business-ready credit risk features.

DROP TABLE IF EXISTS workspace.default.gold_credit_risk_features;

CREATE TABLE workspace.default.gold_credit_risk_features AS
SELECT
    client_id,
    observation_date,
    date_format(observation_date, 'yyyy-MM') AS vintage_month,
    credit_limit,
    gender_code,
    education_code,
    marital_status_code,
    age,
    repayment_status_sep,
    repayment_status_aug,
    repayment_status_jul,
    bill_amount_sep,
    bill_amount_aug,
    payment_amount_sep,
    payment_amount_aug,
    default_flag,

    CASE
        WHEN credit_limit > 0 THEN LEAST(GREATEST(bill_amount_sep / credit_limit, 0), 3)
        ELSE 0
    END AS utilization_rate,

    CASE
        WHEN repayment_status_sep >= 1
          OR repayment_status_aug >= 1
          OR repayment_status_jul >= 1
        THEN 1
        ELSE 0
    END AS recent_delinquency_flag,

    GREATEST(
        COALESCE(repayment_status_sep, 0),
        COALESCE(repayment_status_aug, 0),
        COALESCE(repayment_status_jul, 0)
    ) AS max_recent_repayment_status,

    (COALESCE(bill_amount_sep, 0) + COALESCE(bill_amount_aug, 0)) / 2 AS avg_recent_bill_amount,
    (COALESCE(payment_amount_sep, 0) + COALESCE(payment_amount_aug, 0)) / 2 AS avg_recent_payment_amount,

    CASE
        WHEN credit_limit < 50000 THEN 'Low'
        WHEN credit_limit < 150000 THEN 'Medium'
        WHEN credit_limit < 300000 THEN 'High'
        ELSE 'Very High'
    END AS credit_limit_band

FROM workspace.default.silver_credit_card_clients;
