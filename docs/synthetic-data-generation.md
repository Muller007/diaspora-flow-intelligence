# Synthetic data generation

## Purpose

DiasporaFlow uses fictional transaction records to demonstrate data engineering,
analytics, forecasting and anomaly-detection workflows without using private
customer records.

## Generate the dataset

From the repository root, install the project dependencies and run:

```bash
python -m pip install pandas numpy
python -m src.diasporaflow.data_generation --rows 10000 --seed 42
```

The default output is `data/raw/synthetic_transactions.csv`. You can choose a
different output path:

```bash
python -m src.diasporaflow.data_generation --rows 5000 --seed 123 --output data/raw/test_transactions.csv
```

The same seed and arguments produce the same dataset. Do not overwrite or edit
the raw file manually; later cleaning steps will write to `data/processed/`.

## Important assumptions

- The corridor is hypothetical: South Africa (ZAR) to Zimbabwe (USD).
- The generated ZAR-per-USD rates are illustrative random values, not actual
  exchange-rate history.
- Paydays and December receive modest synthetic volume weighting.
- Pending transactions have no terminal processing time or received amount.
- Completed transactions have an amount received; failed and cancelled
  transactions do not.
- The `is_injected_anomaly` column is synthetic evaluation ground truth. It
  must not be used as an input feature when training an anomaly detector.
- Synthetic anomaly flags are not evidence of fraud or wrongdoing.

## Run tests

```bash
python -m pip install pytest
python -m pytest -q
```
