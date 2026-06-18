"""Scoring helpers for risk bands, IFRS 9 stages, and ECL."""

from __future__ import annotations

import numpy as np
import pandas as pd


def assign_risk_band(probability_of_default: pd.Series) -> pd.Series:
    """Convert Probability of Default into business-friendly risk bands."""
    pd_values = probability_of_default.astype(float)
    conditions = [
        pd_values < 0.05,
        pd_values < 0.15,
        pd_values < 0.30,
    ]
    choices = ["Low", "Medium", "High"]
    return pd.Series(np.select(conditions, choices, default="Very High"), index=pd_values.index)


def assign_ifrs9_stage(df: pd.DataFrame) -> pd.Series:
    """Create simplified IFRS 9 stages for portfolio analytics."""
    pd_values = df["probability_of_default"].astype(float)
    default_flag = df.get("default_flag", 0)
    delinquency_flag = df.get("recent_delinquency_flag", 0)
    max_status = df.get("max_recent_repayment_status", 0)

    conditions = [
        (default_flag == 1) | (max_status >= 3),
        (pd_values >= 0.20) | (delinquency_flag == 1) | (max_status >= 1),
    ]
    choices = ["Stage 3", "Stage 2"]
    return pd.Series(np.select(conditions, choices, default="Stage 1"), index=df.index)


def recommend_action(df: pd.DataFrame) -> pd.Series:
    """Map risk outputs to simple management actions."""
    risk_band = df["risk_band"]
    ifrs9_stage = df["ifrs9_stage"]

    conditions = [
        ifrs9_stage.eq("Stage 3") | risk_band.eq("Very High"),
        risk_band.eq("High"),
        risk_band.eq("Medium"),
    ]
    choices = [
        "Reject or reduce exposure",
        "Manual review",
        "Approve with standard limit",
    ]
    return pd.Series(np.select(conditions, choices, default="Approve"), index=df.index)


def add_score_outputs(df: pd.DataFrame, lgd: float = 0.45) -> pd.DataFrame:
    """Add risk band, ECL, IFRS 9 stage, and recommended action columns."""
    if "probability_of_default" not in df.columns:
        raise ValueError("Column probability_of_default is required before scoring.")

    data = df.copy()
    data["probability_of_default"] = data["probability_of_default"].clip(lower=0, upper=1)
    data["risk_band"] = assign_risk_band(data["probability_of_default"])

    data["exposure_at_default"] = (
        data["credit_limit"].fillna(0) * data.get("utilization_rate", 0).fillna(0)
    ).clip(lower=0)
    data["loss_given_default"] = lgd
    data["expected_credit_loss"] = (
        data["probability_of_default"]
        * data["loss_given_default"]
        * data["exposure_at_default"]
    )
    data["ifrs9_stage"] = assign_ifrs9_stage(data)
    data["recommended_action"] = recommend_action(data)

    return data
