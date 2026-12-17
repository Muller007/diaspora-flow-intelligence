# Initial Data Dictionary

This document defines the proposed transaction-level schema for the synthetic DiasporaFlow dataset. Field names and examples are design choices for this educational project; they are not sourced from a financial institution.

| Field | Proposed type | Example | Definition | Initial validation |
|---|---|---|---|---|
| transaction_id | string | TX000001 | Unique synthetic transaction reference | Required; unique; non-empty |
| transaction_date | datetime | 2026-01-05T09:30:00 | Timestamp payment was initiated | Required; parseable |
| sending_country | string | South Africa | Country where payment originated | Required |
| receiving_country | string | Zimbabwe | Destination country | Required |
| amount_sent | decimal | 1500.00 | Amount in sending currency | Positive; non-null |
| sending_currency | string | ZAR | Currency code for amount_sent | Required; valid code |
| amount_received | decimal | 200.00 | Amount in receiving currency | Positive when available |
| receiving_currency | string | USD | Currency for amount_received | Required when amount_received exists |
| channel | string | Mobile | Synthetic payment channel category | Controlled category |
| processing_hours | decimal | 3.5 | Elapsed hours from initiation to terminal outcome | Non-negative; may be null when unavailable |
| status | string | Completed | Transaction outcome category | Controlled category |
| fee | decimal | 45.00 | Fee charged in documented fee currency | Non-negative; currency must be specified |

## Additional design decisions to resolve

- Add fee_currency before interpreting or aggregating fees.
- Decide whether timestamps are stored in UTC and how local reporting dates are derived.
- Define allowed statuses, including whether pending, cancelled and reversed records are included in each KPI.
- Define whether processing time ends at completion, failure or another terminal event.
- Record synthetic-data generator version and random seed for reproducibility.
- Consider a separate exchange-rate table rather than mixing rate observations into each transaction.

## Data handling rules

- Never aggregate monetary values across currencies without a documented conversion.
- Do not treat a zero processing duration as automatically valid or invalid; inspect its meaning and apply a documented rule.
- Keep raw source data unchanged and write cleaned outputs to a separate processed-data location.
- Record rejected rows and reasons rather than silently dropping them.
