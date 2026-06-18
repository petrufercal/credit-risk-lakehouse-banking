-- Databricks SQL notebook: Silver cleaning.
-- This mirrors sql/create_silver_table.sql.

CREATE OR REPLACE TABLE workspace.default.silver_credit_card_clients
USING DELTA
AS
SELECT
    CAST(client_id AS BIGINT) AS client_id,
    CAST(credit_limit AS DOUBLE) AS credit_limit,
    CAST(gender_code AS INT) AS gender_code,
    CAST(education_code AS INT) AS education_code,
    CAST(marital_status_code AS INT) AS marital_status_code,
    CAST(age AS INT) AS age,
    CAST(repayment_status_sep AS INT) AS repayment_status_sep,
    CAST(repayment_status_aug AS INT) AS repayment_status_aug,
    CAST(repayment_status_jul AS INT) AS repayment_status_jul,
    CAST(repayment_status_jun AS INT) AS repayment_status_jun,
    CAST(repayment_status_may AS INT) AS repayment_status_may,
    CAST(repayment_status_apr AS INT) AS repayment_status_apr,
    CAST(bill_amount_sep AS DOUBLE) AS bill_amount_sep,
    CAST(bill_amount_aug AS DOUBLE) AS bill_amount_aug,
    CAST(bill_amount_jul AS DOUBLE) AS bill_amount_jul,
    CAST(bill_amount_jun AS DOUBLE) AS bill_amount_jun,
    CAST(bill_amount_may AS DOUBLE) AS bill_amount_may,
    CAST(bill_amount_apr AS DOUBLE) AS bill_amount_apr,
    CAST(payment_amount_sep AS DOUBLE) AS payment_amount_sep,
    CAST(payment_amount_aug AS DOUBLE) AS payment_amount_aug,
    CAST(payment_amount_jul AS DOUBLE) AS payment_amount_jul,
    CAST(payment_amount_jun AS DOUBLE) AS payment_amount_jun,
    CAST(payment_amount_may AS DOUBLE) AS payment_amount_may,
    CAST(payment_amount_apr AS DOUBLE) AS payment_amount_apr,
    CASE WHEN CAST(default_flag AS INT) = 1 THEN 1 ELSE 0 END AS default_flag,
    ingestion_file_name,
    ingestion_timestamp,
    current_timestamp() AS silver_updated_at
FROM workspace.default.bronze_credit_card_default
WHERE client_id IS NOT NULL;
