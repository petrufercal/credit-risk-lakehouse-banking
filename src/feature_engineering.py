"""Feature engineering helpers for the credit risk project."""

from __future__ import annotations

import numpy as np
import pandas as pd


BASE_REQUIRED_COLUMNS = [
    "client_id",
    "credit_limit",
    "age",
    "repayment_status_sep",
    "repayment_status_aug",
    "repayment_status_jul",
    "bill_amount_sep",
    "bill_amount_aug",
    "payment_amount_sep",
    "payment_amount_aug",
    "default_flag",
]


def validate_required_columns(df: pd.DataFrame, required_columns: list[str] | None = None) -> None:
    """Raise a clear error if the input data is missing required columns."""
    required = required_columns or BASE_REQUIRED_COLUMNS
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def add_credit_risk_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create simple, explainable credit risk features.

    The first version intentionally uses a small number of features so the
    project stays easy to understand before adding more advanced modelling.
    """
    validate_required_columns(df)
    data = df.copy()

    if "observation_date" in data.columns:
        data["observation_date"] = pd.to_datetime(data["observation_date"], errors="coerce")
        data["vintage_month"] = data["observation_date"].dt.to_period("M").astype(str)

    numeric_columns = [
        "credit_limit",
        "age",
        "repayment_status_sep",
        "repayment_status_aug",
        "repayment_status_jul",
        "bill_amount_sep",
        "bill_amount_aug",
        "payment_amount_sep",
        "payment_amount_aug",
        "default_flag",
    ]
    for column in numeric_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    safe_credit_limit = data["credit_limit"].where(data["credit_limit"] > 0, np.nan)
    data["utilization_rate"] = (
        data["bill_amount_sep"].clip(lower=0).fillna(0) / safe_credit_limit
    ).fillna(0)
    data["utilization_rate"] = data["utilization_rate"].clip(lower=0, upper=3)

    repayment_columns = [
        "repayment_status_sep",
        "repayment_status_aug",
        "repayment_status_jul",
    ]
    data["recent_delinquency_flag"] = (
        data[repayment_columns].fillna(0).ge(1).any(axis=1).astype(int)
    )
    data["max_recent_repayment_status"] = data[repayment_columns].fillna(0).max(axis=1)

    data["avg_recent_bill_amount"] = data[["bill_amount_sep", "bill_amount_aug"]].mean(axis=1)
    data["avg_recent_payment_amount"] = data[
        ["payment_amount_sep", "payment_amount_aug"]
    ].mean(axis=1)

    data["payment_to_bill_ratio"] = np.where(
        data["avg_recent_bill_amount"] > 0,
        data["avg_recent_payment_amount"] / data["avg_recent_bill_amount"],
        0,
    )
    data["payment_to_bill_ratio"] = data["payment_to_bill_ratio"].clip(lower=0, upper=3)

    data["credit_limit_band"] = pd.cut(
        data["credit_limit"].fillna(0),
        bins=[-np.inf, 50_000, 150_000, 300_000, np.inf],
        labels=["Low", "Medium", "High", "Very High"],
    ).astype(str)

    return data
