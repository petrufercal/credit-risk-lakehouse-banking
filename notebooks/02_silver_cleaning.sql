-- Databricks SQL notebook: Silver cleaning.
-- This mirrors sql/create_silver_table.sql.

DROP TABLE IF EXISTS workspace.default.silver_credit_card_clients;

CREATE TABLE workspace.default.silver_credit_card_clients AS
SELECT
    CAST(client_id AS BIGINT) AS client_id,
    CAST(observation_date AS DATE) AS observation_date,
    CAST(credit_limit AS DOUBLE) AS credit_limit,
    CAST(gender_code AS INT) AS gender_code,
    CAST(education_code AS INT) AS education_code,
    CAST(marital_status_code AS INT) AS marital_status_code,
    CAST(age AS INT) AS age,
    CAST(repayment_status_sep AS INT) AS repayment_status_sep,
    CAST(repayment_status_aug AS INT) AS repayment_status_aug,
    CAST(repayment_status_jul AS INT) AS repayment_status_jul,
    CAST(bill_amount_sep AS DOUBLE) AS bill_amount_sep,
    CAST(bill_amount_aug AS DOUBLE) AS bill_amount_aug,
    CAST(payment_amount_sep AS DOUBLE) AS payment_amount_sep,
    CAST(payment_amount_aug AS DOUBLE) AS payment_amount_aug,
    CASE WHEN CAST(default_flag AS INT) = 1 THEN 1 ELSE 0 END AS default_flag,
    current_timestamp() AS silver_updated_at
FROM workspace.default.bronze_credit_card_default
WHERE client_id IS NOT NULL
  AND observation_date IS NOT NULL
  AND credit_limit IS NOT NULL;
