"""Generate a larger synthetic credit risk dataset.

Run from the repository root:

    python src/generate_synthetic_data.py

The output is synthetic and safe for a public portfolio repository.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def _repayment_status(rng: np.random.Generator, risk_score: np.ndarray) -> np.ndarray:
    """Create repayment statuses similar to credit card default datasets."""
    random_values = rng.random(len(risk_score))
    status = np.full(len(risk_score), 0)

    status[random_values < 0.12] = -1
    status[random_values < 0.05] = -2

    delinquency_threshold = 0.78 - (risk_score * 0.45)
    status[random_values > delinquency_threshold] = 1
    status[random_values > delinquency_threshold + 0.10] = 2
    status[random_values > delinquency_threshold + 0.17] = 3
    status[random_values > delinquency_threshold + 0.22] = 4

    return status


def generate_dataset(rows_per_day: int = 10, year: int = 2025, seed: int = 42) -> pd.DataFrame:
    """Generate synthetic credit card default records for one full year."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range(f"{year}-01-01", f"{year}-12-31", freq="D")
    row_count = len(dates) * rows_per_day

    observation_date = np.repeat(dates, rows_per_day)
    client_id = np.arange(1, row_count + 1)

    credit_limits = rng.choice(
        [20_000, 30_000, 50_000, 70_000, 90_000, 120_000, 150_000, 200_000, 300_000, 500_000],
        size=row_count,
        p=[0.10, 0.10, 0.17, 0.12, 0.11, 0.13, 0.10, 0.09, 0.05, 0.03],
    )
    age = np.clip(rng.normal(loc=38, scale=10, size=row_count).round(), 21, 72).astype(int)

    gender_code = rng.choice([1, 2], size=row_count, p=[0.45, 0.55])
    education_code = rng.choice([1, 2, 3, 4], size=row_count, p=[0.32, 0.43, 0.20, 0.05])
    marital_status_code = rng.choice([1, 2, 3], size=row_count, p=[0.46, 0.49, 0.05])

    # Risk is synthetic but designed to be learnable by the model.
    base_risk = rng.beta(a=2.0, b=5.0, size=row_count)
    low_limit_factor = np.where(credit_limits <= 50_000, 0.10, 0)
    young_factor = np.where(age < 27, 0.07, 0)
    seasonal_factor = np.where(pd.Series(observation_date).dt.month.isin([11, 12]), 0.04, 0)
    risk_score = np.clip(base_risk + low_limit_factor + young_factor + seasonal_factor, 0, 1)

    utilization = np.clip(rng.beta(1.8 + risk_score * 3.5, 3.0, size=row_count), 0.02, 1.35)
    bill_amount_sep = np.maximum(0, credit_limits * utilization + rng.normal(0, 1200, row_count)).round(2)
    bill_amount_aug = np.maximum(0, bill_amount_sep * rng.normal(0.96, 0.12, row_count)).round(2)

    repayment_status_sep = _repayment_status(rng, risk_score)
    repayment_status_aug = _repayment_status(rng, risk_score * 0.95)
    repayment_status_jul = _repayment_status(rng, risk_score * 0.90)

    payment_ratio = np.clip(rng.normal(0.30 - risk_score * 0.14, 0.10, row_count), 0.02, 0.85)
    payment_amount_sep = np.maximum(0, bill_amount_sep * payment_ratio).round(2)
    payment_amount_aug = np.maximum(0, bill_amount_aug * payment_ratio * rng.normal(1.0, 0.12, row_count)).round(2)

    recent_delinquency = (
        (repayment_status_sep >= 1)
        | (repayment_status_aug >= 1)
        | (repayment_status_jul >= 1)
    ).astype(int)

    max_recent_status = np.maximum.reduce(
        [repayment_status_sep, repayment_status_aug, repayment_status_jul]
    )
    default_logit = (
        -3.30
        + np.clip(repayment_status_sep, 0, 4) * 0.45
        + np.clip(repayment_status_aug, 0, 4) * 0.30
        + np.clip(repayment_status_jul, 0, 4) * 0.20
        + max_recent_status.clip(0, 4) * 0.25
        + utilization * 1.00
        + (payment_ratio < 0.12) * 0.55
        + (credit_limits <= 50_000) * 0.20
        + (age < 27) * 0.15
        + seasonal_factor * 2.00
    )
    default_probability = 1 / (1 + np.exp(-default_logit))
    default_probability = np.clip(default_probability, 0.01, 0.85)
    default_flag = rng.binomial(1, default_probability)

    return pd.DataFrame(
        {
            "client_id": client_id,
            "observation_date": pd.Series(observation_date).dt.strftime("%Y-%m-%d"),
            "credit_limit": credit_limits,
            "gender_code": gender_code,
            "education_code": education_code,
            "marital_status_code": marital_status_code,
            "age": age,
            "repayment_status_sep": repayment_status_sep,
            "repayment_status_aug": repayment_status_aug,
            "repayment_status_jul": repayment_status_jul,
            "bill_amount_sep": bill_amount_sep,
            "bill_amount_aug": bill_amount_aug,
            "payment_amount_sep": payment_amount_sep,
            "payment_amount_aug": payment_amount_aug,
            "default_flag": default_flag,
        }
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate synthetic credit risk sample data.")
    parser.add_argument("--rows-per-day", type=int, default=10)
    parser.add_argument("--year", type=int, default=2025)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--output",
        default="data/sample/credit_card_default_1y_3650.csv",
        help="Output CSV path.",
    )
    args = parser.parse_args()

    dataset = generate_dataset(rows_per_day=args.rows_per_day, year=args.year, seed=args.seed)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    dataset.to_csv(output_path, index=False)

    print(f"Generated {len(dataset):,} synthetic rows")
    print(f"Date range: {dataset['observation_date'].min()} to {dataset['observation_date'].max()}")
    print(f"Default rate: {dataset['default_flag'].mean():.2%}")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
