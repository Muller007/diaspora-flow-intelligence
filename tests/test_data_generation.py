import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from diasporaflow.data_generation import generate_transactions  # noqa: E402


def test_generator_is_reproducible():
    first = generate_transactions(n_rows=100, seed=7)
    second = generate_transactions(n_rows=100, seed=7)
    pd.testing.assert_frame_equal(first, second)


def test_transaction_ids_are_unique_and_required_fields_present():
    frame = generate_transactions(n_rows=250, seed=11)
    assert frame["transaction_id"].is_unique
    assert frame["transaction_id"].notna().all()
    assert frame["amount_sent"].gt(0).all()
    assert set(frame["sending_currency"]) == {"ZAR"}
    assert set(frame["receiving_currency"]) == {"USD"}


def test_only_completed_transactions_have_received_amounts():
    frame = generate_transactions(n_rows=500, seed=21)
    completed = frame["status"].eq("Completed")
    assert frame.loc[completed, "amount_received"].notna().all()
    assert frame.loc[~completed, "amount_received"].isna().all()


def test_pending_transactions_have_no_terminal_processing_time():
    frame = generate_transactions(n_rows=500, seed=31)
    pending = frame["status"].eq("Pending")
    assert frame.loc[pending, "processing_hours"].isna().all()
    assert frame.loc[pending, "terminal_at_utc"].isna().all()


def test_anomaly_flag_is_boolean():
    frame = generate_transactions(n_rows=500, seed=41)
    assert frame["is_injected_anomaly"].dtype == bool
