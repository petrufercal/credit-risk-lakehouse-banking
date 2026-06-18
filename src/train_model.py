"""Train a beginner-friendly Probability of Default model.

Run from the repository root:

    python src/train_model.py
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from feature_engineering import add_credit_risk_features
from scoring import add_score_outputs


FEATURE_COLUMNS = [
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
    "payment_to_bill_ratio",
]


def build_model() -> Pipeline:
    """Create a simple modelling pipeline."""
    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            (
                "model",
                LogisticRegression(
                    max_iter=1000,
                    class_weight="balanced",
                    random_state=42,
                ),
            ),
        ]
    )


def train(input_path: Path, output_path: Path) -> None:
    """Train the model and export a scored CSV."""
    raw = pd.read_csv(input_path)
    data = add_credit_risk_features(raw)

    target_column = "default_flag"
    X = data[FEATURE_COLUMNS]
    y = data[target_column].astype(int)

    stratify_target = y if y.nunique() == 2 and y.value_counts().min() >= 2 else None
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=stratify_target,
    )

    model = build_model()
    model.fit(X_train, y_train)

    test_probability = model.predict_proba(X_test)[:, 1]
    test_prediction = (test_probability >= 0.50).astype(int)

    auc = roc_auc_score(y_test, test_probability)
    precision = precision_score(y_test, test_prediction, zero_division=0)
    recall = recall_score(y_test, test_prediction, zero_division=0)

    print("Model metrics")
    print(f"AUC: {auc:.3f}")
    print(f"Precision: {precision:.3f}")
    print(f"Recall: {recall:.3f}")
    print()
    print("Classification report")
    print(classification_report(y_test, test_prediction, zero_division=0))

    data["probability_of_default"] = model.predict_proba(data[FEATURE_COLUMNS])[:, 1]
    scored = add_score_outputs(data)

    output_columns = [
        "client_id",
        "observation_date",
        "vintage_month",
        "credit_limit",
        "age",
        "default_flag",
        "probability_of_default",
        "risk_band",
        "ifrs9_stage",
        "exposure_at_default",
        "loss_given_default",
        "expected_credit_loss",
        "utilization_rate",
        "recent_delinquency_flag",
        "recommended_action",
    ]
    output_columns = [column for column in output_columns if column in scored.columns]

    output_path.parent.mkdir(parents=True, exist_ok=True)
    scored[output_columns].to_csv(output_path, index=False)
    print(f"Scored dataset written to: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Train a simple PD model.")
    parser.add_argument(
        "--input",
        default="data/sample/credit_card_default_1y_3650.csv",
        help="Input CSV file.",
    )
    parser.add_argument(
        "--output",
        default="data/sample/credit_risk_scored_sample.csv",
        help="Output scored CSV file.",
    )
    args = parser.parse_args()

    train(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()
