# Business Requirements — DiasporaFlow Intelligence

## 1. Purpose

Build an educational, portfolio-grade analytics platform that demonstrates how transaction-level data can support monitoring and analysis of cross-border payment activity.

This is a hypothetical use case, not a statement about the internal systems, needs or performance of any named financial institution.

## 2. Problem statement

A financial-services operations or analytics team may need a consistent view of transaction volumes, values, completion outcomes and processing times across payment corridors. DiasporaFlow will demonstrate how structured data can be validated, analysed and presented to support operational understanding and planning.

## 3. Intended users

- Financial data analyst: investigates transaction patterns, values and trends.
- Operations manager: monitors volumes, completion outcomes and processing delays.
- Risk analyst: reviews unusual patterns as leads for further investigation.
- Management stakeholder: consumes concise performance indicators and forecasts.

## 4. Scope

### In scope

1. Import CSV transaction data.
2. Validate schema, types, ranges, uniqueness and missingness.
3. Calculate volume, value, completion rate and processing-time KPIs.
4. Segment analysis by corridor, channel, status and time period.
5. Analyse delays and data-quality exceptions.
6. Forecast daily transaction volume and compare against naive baselines.
7. Identify unusual patterns with interpretable methods.
8. Present findings through charts, reports and a dashboard.
9. Provide reproducible code, tests and documentation.

### Out of scope

- Processing or initiating real payments.
- Accessing private financial-institution or customer data.
- Automated fraud determinations or customer risk decisions.
- Automated payment blocking, rejection, credit approval or investment advice.
- Claims that synthetic data represents actual market or company performance.

## 5. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Load transaction records from CSV | Must |
| FR-02 | Validate required columns and data types | Must |
| FR-03 | Report missing, duplicate and invalid records | Must |
| FR-04 | Calculate transaction volume and value | Must |
| FR-05 | Calculate completion rate using an explicit status definition | Must |
| FR-06 | Analyse processing time for eligible completed transactions | Must |
| FR-07 | Filter and compare corridors, channels and periods | Should |
| FR-08 | Aggregate transactions into a daily time series | Must |
| FR-09 | Compare forecasts against simple baselines on chronological holdouts | Should |
| FR-10 | Flag unusual observations with explanations | Should |
| FR-11 | Export summary tables and charts | Could |
| FR-12 | Provide an interactive dashboard | Should |

## 6. Non-functional requirements

- Reproducibility: a documented process can recreate outputs from source data.
- Privacy: no personal or confidential transaction data is published.
- Explainability: KPI definitions and analytical assumptions are documented.
- Testability: core transformations and calculations have automated tests.
- Maintainability: reusable logic is separated from exploratory notebooks.
- Portability: setup instructions allow another user to run the project.
- Accessibility: charts have clear labels, units and explanatory context.

## 7. KPI definitions

- Transaction volume: count of records in the defined reporting population.
- Completed transaction count: count of records whose status is classified as completed.
- Completion rate: completed count divided by eligible total count, multiplied by 100. The eligible population and treatment of pending/cancelled records must be documented.
- Total amount sent: sum of amounts sent, reported separately by sending currency unless converted using a documented exchange-rate convention.
- Average processing time: mean processing duration for records with valid processing durations and a status eligible under the metric definition. The initial version will use completed transactions only.
- Delay rate: share of eligible transactions whose processing duration exceeds a documented threshold. The threshold will be treated as a project assumption, not an industry standard.

## 8. Success criteria

1. Data validation produces a clear quality report.
2. KPI calculations are reproducible and tested.
3. Dashboard displays the agreed core indicators and filters.
4. Forecasts are evaluated chronologically and compared with a naive baseline.
5. Anomaly flags include reasons and are presented for human review.
6. Repository documentation explains data provenance, assumptions and limitations.
7. A new user can follow the setup instructions to reproduce the demonstration.

## 9. Assumptions and risks

- Transaction-level records will initially be synthetic.
- Currency amounts in different currencies will not be summed together.
- Processing-time definitions and status mappings must be explicit.
- Synthetic patterns may not reflect real customer behaviour.
- Anomaly detection may generate false positives and false negatives.
- Public contextual datasets may have different definitions, coverage and reporting periods; they will not be joined without checking compatibility.

## 10. Governance

Only synthetic data or public data with verified reuse terms will be committed. Secrets, personal data and confidential information must never be stored in the repository. Any future use of real financial data would require appropriate authorisation, legal review, security controls and privacy safeguards.
