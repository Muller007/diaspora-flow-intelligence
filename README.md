# DiasporaFlow Intelligence

**A portfolio-grade financial data analytics project for cross-border payments and diaspora financial flows.**

DiasporaFlow explores how transaction-level data can support operational monitoring, corridor analysis, short-term transaction-volume forecasting and explainable anomaly investigation.

> **Portfolio and educational project:** This repository uses synthetic transaction data and appropriately licensed public datasets. It is not affiliated with Bard Santner and does not represent its internal systems, customers, products, performance or requirements. It does not make payment, credit, fraud or investment decisions.

## Business context

Financial institutions serving cross-border customers need clear visibility into transaction activity, payment processing performance and changing demand. DiasporaFlow demonstrates an analytical workflow that turns structured transaction records into operational indicators and decision-support insights.

The project is designed around a hypothetical South Africa-to-Zimbabwe remittance corridor, with the ability to extend to additional corridors.

## Planned capabilities

- Import and validate transaction-level CSV data.
- Measure transaction volumes, values, completion rates and processing times.
- Compare activity across corridors, channels and time periods.
- Explore operational delays and data-quality issues.
- Forecast daily transaction volumes using time-aware validation and baseline comparisons.
- Flag unusual patterns for human review.
- Present results through an interactive dashboard and documented analytical reports.

An anomaly is an investigation signal, not evidence of fraud. The project will not automatically block, reject or label customers.

## Project roadmap

1. Foundation: business requirements, data dictionary, repository structure and project governance.
2. Synthetic data: reproducible transaction generator and validation rules.
3. Exploratory analysis: data profiling, cleaning, KPIs and visualisations.
4. SQL analytics: structured storage and repeatable queries.
5. Forecasting: daily aggregation, baseline models and time-series evaluation.
6. Anomaly analysis: explainable methods and human-review workflow.
7. Application: dashboard and API.
8. Quality and delivery: tests, deployment, documentation and portfolio case study.

## Initial technology stack

Python, Pandas, NumPy, Matplotlib/Plotly, PostgreSQL, Statsmodels, Scikit-learn, Streamlit, FastAPI, Pytest and GitHub Actions. Tools will be introduced as the project requires them.

## Repository structure

```text
.
├── data/
│   ├── raw/          # Original synthetic or licensed source data
│   └── processed/    # Reproducibly transformed data
├── docs/             # Requirements, data dictionary and decisions
├── notebooks/        # Exploratory analysis and experiments
├── reports/          # Generated charts and analytical outputs
├── src/              # Reusable project code
├── tests/            # Automated tests
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting started

The initial repository foundation is being developed. Setup instructions will be added alongside the first runnable implementation.

## Data governance and responsible use

- Do not commit real customer records, personal information, credentials or confidential company data.
- Use synthetic data for transaction-level demonstrations.
- Check licence and attribution requirements before reusing public datasets.
- Document assumptions, limitations, units, currency conventions and data transformations.
- Treat model outputs as decision support requiring human interpretation.

## Career portfolio objective

The aim is to demonstrate practical financial data analysis, Python and SQL skills, time-series reasoning, model evaluation, software quality and the ability to communicate business implications to financial-services stakeholders.

## Status

**Current milestone:** Project foundation and requirements.
