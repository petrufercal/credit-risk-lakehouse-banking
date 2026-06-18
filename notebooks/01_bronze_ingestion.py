# Databricks notebook source
"""Bronze ingestion notebook for the UCI credit card default dataset.

Upload the CSV to Databricks first, then update raw_path below.
"""

from pyspark.sql import functions as F


raw_path = "/FileStore/credit-risk-lakehouse/UCI_Credit_Card.csv"
target_table = "workspace.default.bronze_credit_card_default"

raw_df = (
    spark.read.option("header", True)
    .option("inferSchema", True)
    .csv(raw_path)
)

rename_map = {
    "ID": "client_id",
    "LIMIT_BAL": "credit_limit",
    "SEX": "gender_code",
    "EDUCATION": "education_code",
    "MARRIAGE": "marital_status_code",
    "AGE": "age",
    "PAY_0": "repayment_status_sep",
    "PAY_2": "repayment_status_aug",
    "PAY_3": "repayment_status_jul",
    "PAY_4": "repayment_status_jun",
    "PAY_5": "repayment_status_may",
    "PAY_6": "repayment_status_apr",
    "BILL_AMT1": "bill_amount_sep",
    "BILL_AMT2": "bill_amount_aug",
    "BILL_AMT3": "bill_amount_jul",
    "BILL_AMT4": "bill_amount_jun",
    "BILL_AMT5": "bill_amount_may",
    "BILL_AMT6": "bill_amount_apr",
    "PAY_AMT1": "payment_amount_sep",
    "PAY_AMT2": "payment_amount_aug",
    "PAY_AMT3": "payment_amount_jul",
    "PAY_AMT4": "payment_amount_jun",
    "PAY_AMT5": "payment_amount_may",
    "PAY_AMT6": "payment_amount_apr",
    "default payment next month": "default_flag",
}

standardized_df = raw_df
for source_column, target_column in rename_map.items():
    if source_column in standardized_df.columns:
        standardized_df = standardized_df.withColumnRenamed(source_column, target_column)

bronze_df = (
    standardized_df
    .withColumn("ingestion_file_name", F.input_file_name())
    .withColumn("ingestion_timestamp", F.current_timestamp())
)

(
    bronze_df.write.format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable(target_table)
)

display(spark.table(target_table).limit(10))
