"""Beginner-friendly data quality checks for credit risk outputs."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = [
    "client_id",
    "credit_limit",
    "age",
    "default_flag",
]

ALLOWED_RISK_BANDS = {"Low", "Medium", "High", "Very High"}
ALLOWED_IFRS9_STAGES = {"Stage 1", "Stage 2", "Stage 3"}


def _result(check: str, failed_records: int, details: str) -> dict[str, object]:
    return {
        "check": check,
        "status": "PASS" if failed_records == 0 else "FAIL",
        "failed_records": int(failed_records),
        "details": details,
    }


def run_quality_checks(df: pd.DataFrame) -> pd.DataFrame:
    """Return a check summary with PASS/FAIL status for each rule."""
    results: list[dict[str, object]] = []

    missing_columns = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    results.append(
        _result(
            "required_columns_present",
            len(missing_columns),
            "Missing columns: " + ", ".join(missing_columns) if missing_columns else "All required columns found.",
        )
    )

    if "client_id" in df.columns:
        results.append(
            _result("client_id_not_null", df["client_id"].isna().sum(), "Client ID should never be null.")
        )
        results.append(
            _result(
                "client_id_unique",
                df["client_id"].duplicated().sum(),
                "Each client should appear once in the scored export.",
            )
        )

    if "observation_date" in df.columns:
        parsed_dates = pd.to_datetime(df["observation_date"], errors="coerce")
        results.append(
            _result(
                "observation_date_valid",
                parsed_dates.isna().sum(),
                "Observation date should be a valid date.",
            )
        )

    if "default_flag" in df.columns:
        invalid_default = ~df["default_flag"].isin([0, 1])
        results.append(
            _result("default_flag_0_or_1", invalid_default.sum(), "Default flag must be 0 or 1.")
        )

    if "probability_of_default" in df.columns:
        invalid_pd = ~df["probability_of_default"].between(0, 1, inclusive="both")
        results.append(
            _result("probability_of_default_between_0_and_1", invalid_pd.sum(), "PD must be between 0 and 1.")
        )

    if "expected_credit_loss" in df.columns:
        invalid_ecl = df["expected_credit_loss"] < 0
        results.append(
            _result("expected_credit_loss_not_negative", invalid_ecl.sum(), "ECL cannot be negative.")
        )

    if "exposure_at_default" in df.columns:
        invalid_ead = df["exposure_at_default"] < 0
        results.append(
            _result("exposure_at_default_not_negative", invalid_ead.sum(), "EAD cannot be negative.")
        )

    if "risk_band" in df.columns:
        invalid_risk_band = ~df["risk_band"].isin(ALLOWED_RISK_BANDS)
        results.append(
            _result("risk_band_allowed_values", invalid_risk_band.sum(), "Risk band must use approved labels.")
        )

    if "ifrs9_stage" in df.columns:
        invalid_stage = ~df["ifrs9_stage"].isin(ALLOWED_IFRS9_STAGES)
        results.append(
            _result("ifrs9_stage_allowed_values", invalid_stage.sum(), "IFRS 9 stage must use approved labels.")
        )

    return pd.DataFrame(results)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run credit risk data quality checks.")
    parser.add_argument(
        "--input",
        default="data/sample/credit_risk_scored_sample.csv",
        help="CSV file to validate.",
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    df = pd.read_csv(input_path)
    summary = run_quality_checks(df)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
