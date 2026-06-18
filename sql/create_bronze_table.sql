-- Bronze table for the first credit risk dataset.
-- In Databricks, run this after uploading a CSV or before appending standardized rows.

CREATE SCHEMA IF NOT EXISTS workspace.default;

CREATE OR REPLACE TABLE workspace.default.bronze_credit_card_default (
    client_id BIGINT,
    credit_limit DOUBLE,
    gender_code INT,
    education_code INT,
    marital_status_code INT,
    age INT,
    repayment_status_sep INT,
    repayment_status_aug INT,
    repayment_status_jul INT,
    repayment_status_jun INT,
    repayment_status_may INT,
    repayment_status_apr INT,
    bill_amount_sep DOUBLE,
    bill_amount_aug DOUBLE,
    bill_amount_jul DOUBLE,
    bill_amount_jun DOUBLE,
    bill_amount_may DOUBLE,
    bill_amount_apr DOUBLE,
    payment_amount_sep DOUBLE,
    payment_amount_aug DOUBLE,
    payment_amount_jul DOUBLE,
    payment_amount_jun DOUBLE,
    payment_amount_may DOUBLE,
    payment_amount_apr DOUBLE,
    default_flag INT,
    ingestion_file_name STRING,
    ingestion_timestamp TIMESTAMP
)
USING DELTA;
