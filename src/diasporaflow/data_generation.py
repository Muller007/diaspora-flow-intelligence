"""Generate reproducible synthetic remittance transactions for DiasporaFlow.

All records are fictional. The exchange rates and transaction behaviour are
illustrative assumptions, not historical market data or institutional records.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def generate_transactions(
    n_rows: int = 10_000,
    seed: int = 42,
    start_date: str = "2024-01-01",
    end_date: str = "2026-12-31",
) -> pd.DataFrame:
    """Return a deterministic, fictional South Africa-to-Zimbabwe dataset."""
    if n_rows <= 0:
        raise ValueError("n_rows must be greater than zero")

    start = pd.Timestamp(start_date, tz="UTC")
    end = pd.Timestamp(end_date, tz="UTC") + pd.Timedelta(days=1)
    if start >= end:
        raise ValueError("start_date must be on or before end_date")

    rng = np.random.default_rng(seed)

    # Give paydays and December slightly more transaction activity.
    days = pd.date_range(start.normalize(), end.normalize(), inclusive="left", freq="D")
    day_weights = np.ones(len(days), dtype=float)
    for i, day in enumerate(days):
        if day.day <= 5 or day.day >= 25:
            day_weights[i] *= 1.6
        if day.month == 12:
            day_weights[i] *= 1.25
    day_weights /= day_weights.sum()

    chosen_days = rng.choice(days.to_numpy(), size=n_rows, p=day_weights)
    seconds = rng.integers(0, 86_400, size=n_rows)
    timestamps = pd.to_datetime(chosen_days, utc=True) + pd.to_timedelta(seconds, unit="s")

    channels = rng.choice(
        ["Mobile App", "Bank Transfer", "Agent"],
        size=n_rows,
        p=[0.55, 0.30, 0.15],
    )
    amounts = rng.lognormal(mean=np.log(1_800), sigma=0.65, size=n_rows)
    amounts = np.clip(amounts, 100, 30_000).round(2)

    # Illustrative synthetic ZAR-per-USD rates; not actual historical rates.
    exchange_rates = np.clip(rng.normal(18.2, 0.65, n_rows), 16.0, 20.5).round(4)

    completion_probability = np.select(
        [channels == "Mobile App", channels == "Bank Transfer"],
        [0.965, 0.945],
        default=0.925,
    )
    draw = rng.random(n_rows)
    statuses = np.where(
        draw < completion_probability,
        "Completed",
        np.where(draw < completion_probability + 0.025, "Pending",
                 np.where(draw < completion_probability + 0.055, "Failed", "Cancelled")),
    )

    typical_hours = np.select(
        [channels == "Mobile App", channels == "Bank Transfer"],
        [1.2, 5.0],
        default=2.8,
    )
    processing_hours = rng.gamma(shape=2.0, scale=typical_hours / 2.0, size=n_rows)
    processing_hours = np.where(statuses == "Pending", np.nan, processing_hours)

    # Inject a small number of known unusual records for later model evaluation.
    # Keep this label out of model features; it is evaluation-only ground truth.
    injected = rng.random(n_rows) < 0.008
    amount_anomalies = injected & (rng.random(n_rows) < 0.5)
    delay_anomalies = injected & ~amount_anomalies
    amounts[amount_anomalies] = np.clip(
        amounts[amount_anomalies] * rng.uniform(5, 12, amount_anomalies.sum()),
        100,
        250_000,
    ).round(2)
    processing_hours[delay_anomalies & (statuses != "Pending")] *= rng.uniform(
        8, 20, (delay_anomalies & (statuses != "Pending")).sum()
    )

    fees = np.clip(amounts * rng.uniform(0.008, 0.018, n_rows) + 12, 15, 350).round(2)
    completed = statuses == "Completed"
    received = np.where(completed, (amounts / exchange_rates).round(2), np.nan)

    terminal_at = pd.Series(pd.NaT, index=np.arange(n_rows), dtype="datetime64[ns, UTC]")
    terminal_mask = statuses != "Pending"
    terminal_at.loc[terminal_mask] = (
        timestamps[terminal_mask]
        + pd.to_timedelta(processing_hours[terminal_mask], unit="h")
    )

    data = pd.DataFrame(
        {
            "transaction_id": [f"DF{number:08d}" for number in range(1, n_rows + 1)],
            "transaction_timestamp_utc": timestamps,
            "sending_country": "South Africa",
            "receiving_country": "Zimbabwe",
            "sending_currency": "ZAR",
            "amount_sent": amounts,
            "receiving_currency": "USD",
            "amount_received": received,
            "zar_per_usd": exchange_rates,
            "fee_amount": fees,
            "fee_currency": "ZAR",
            "channel": channels,
            "status": statuses,
            "processing_hours": np.round(processing_hours, 3),
            "terminal_at_utc": terminal_at,
            "is_injected_anomaly": injected,
        }
    )
    return data.sort_values("transaction_timestamp_utc").reset_index(drop=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=int, default=10_000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=Path("data/raw/synthetic_transactions.csv"))
    args = parser.parse_args()

    frame = generate_transactions(n_rows=args.rows, seed=args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(args.output, index=False)
    print(f"Created {len(frame):,} synthetic transactions: {args.output}")
    print(frame["status"].value_counts(normalize=True).mul(100).round(2).to_string())


if __name__ == "__main__":
    main()
