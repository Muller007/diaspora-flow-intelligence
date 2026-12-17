# Project Roadmap

## Milestone 1 — Foundation

- [x] Create repository
- [x] Create project foundation branch
- [ ] Finalise business requirements
- [ ] Review initial data dictionary
- [ ] Establish Python environment and project structure

## Milestone 2 — Synthetic data engineering

- [ ] Design reproducible data generator
- [ ] Generate transaction records across selected corridors
- [ ] Add controlled edge cases and simulated anomalies
- [ ] Validate schema, ranges, uniqueness and missing values
- [ ] Document generator assumptions and random seed

## Milestone 3 — Exploratory data analysis

- [ ] Profile data quality
- [ ] Define and calculate core KPIs
- [ ] Analyse transaction values and processing times
- [ ] Compare corridors, channels and time periods
- [ ] Communicate limitations and findings

## Milestone 4 — SQL and data storage

- [ ] Design relational schema
- [ ] Load cleaned records into PostgreSQL
- [ ] Write analytical queries
- [ ] Compare SQL results with Python calculations

## Milestone 5 — Time-series forecasting

- [ ] Create daily transaction-volume series
- [ ] Check missing dates and temporal patterns
- [ ] Build naive and seasonal-naive baselines
- [ ] Use chronological train/validation/test splits
- [ ] Evaluate forecasts with suitable metrics
- [ ] Document uncertainty and limitations

## Milestone 6 — Anomaly analysis

- [ ] Define anomaly use cases
- [ ] Build interpretable statistical baselines
- [ ] Evaluate false positives and false negatives on simulated cases
- [ ] Provide explanations and human-review guidance

## Milestone 7 — Product interface

- [ ] Build interactive Streamlit dashboard
- [ ] Add filters and clear KPI definitions
- [ ] Add FastAPI endpoints where useful
- [ ] Add input validation and error handling

## Milestone 8 — Quality and portfolio delivery

- [ ] Add unit and integration tests
- [ ] Add CI workflow
- [ ] Containerise application
- [ ] Deploy demonstration
- [ ] Publish screenshots and case study
- [ ] Prepare a concise professional project presentation

## Working agreement

Work on feature branches. Keep main stable. Use focused commits and pull requests. Do not publish confidential or personal data.
