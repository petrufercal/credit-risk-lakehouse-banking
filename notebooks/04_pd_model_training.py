# Databricks notebook source
"""Train a simple Probability of Default model in Databricks.

This is a starter notebook. The local version lives in src/train_model.py.
"""

import mlflow
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


source_table = "workspace.default.gold_credit_risk_features"
target_table = "workspace.default.gold_credit_risk_scored"

features = [
    "credit_limit",
    "age",
    "repayment_status_sep",
    "repayment_status_aug",
    "repayment_status_jul",
    "bill_amount_sep",
    "bill_amount_aug",
    "payment_amount_sep",
    "payment_amount_aug",
    "utilization_rate",
    "recent_delinquency_flag",
    "max_recent_repayment_status",
]

spark_df = spark.table(source_table)
data = spark_df.toPandas()

X = data[features]
y = data["default_flag"].astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y,
)

pipeline = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42)),
    ]
)

with mlflow.start_run(run_name="credit-risk-logistic-regression"):
    pipeline.fit(X_train, y_train)
    test_probability = pipeline.predict_proba(X_test)[:, 1]
    test_prediction = (test_probability >= 0.50).astype(int)

    mlflow.log_metric("auc", roc_auc_score(y_test, test_probability))
    mlflow.log_metric("precision", precision_score(y_test, test_prediction, zero_division=0))
    mlflow.log_metric("recall", recall_score(y_test, test_prediction, zero_division=0))
    mlflow.sklearn.log_model(pipeline, "model")

data["probability_of_default"] = pipeline.predict_proba(data[features])[:, 1]
data["risk_band"] = pd.cut(
    data["probability_of_default"],
    bins=[0, 0.05, 0.15, 0.30, 1.00],
    labels=["Low", "Medium", "High", "Very High"],
    include_lowest=True,
).astype(str)

scored_spark_df = spark.createDataFrame(data)
(
    scored_spark_df.write.format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable(target_table)
)

display(spark.table(target_table).limit(10))
