# M1 – Data Quality and Cleaning Report

## 1. Objective

Prepare a reliable delivered-order dataset for the Zippto Night Owl business analysis. The raw order data contained duplicate records, test transactions, multiple order statuses, inconsistent city labels, mixed timestamp conventions, and refund records linked to original orders.

## 2. Source data

Primary source: `orders.csv`  
Supporting sources: customer, store, rider, cost and refund-related data files.

The raw order table included fields such as `order_id`, `customer_id`, `store_id`, `rider_id`, `city`, `created_at`, `source_system`, `status`, `gmv`, `discount`, `delivery_fee`, `promised_minutes`, `delivered_minutes` and `is_test`.

## 3. Data-quality findings and treatment

| Issue | Observed count / evidence | Treatment |
|---|---:|---|
| Exact duplicate order rows | 1,133 | Removed duplicate rows before analysis. |
| Test orders | 917 | Excluded records flagged as test data. |
| Delivered orders | 321,328 | Retained delivered records for the delivered-order analysis, subject to deduplication and test-order exclusion. |
| Refunded records | 10,128 | Kept separate from delivered-order records and matched to the original order using the refund order ID convention. |
| Cancelled orders | 8,793 | Excluded from delivered-order performance calculations. |
| UTC timestamps from `legacy_pos` | 102,224 | Converted from UTC to Indian Standard Time before deriving local hour, date and day/night period. |
| Inconsistent city labels | Multiple variants | Standardised city names into the canonical city labels used in reporting. |

**Important timestamp rule:** records from `legacy_pos` used UTC timestamps (marked with `Z`), while app-originated timestamps were already local IST values without a timezone marker. The source-system distinction was used to avoid applying the UTC-to-IST conversion to timestamps that were already local.

**Refund matching rule:** refund order IDs carried a `-R` suffix. The suffix was removed to identify the corresponding original order. Refund rows were not treated as ordinary delivered orders.

## 4. Cleaning workflow

1. Loaded the raw order and supporting datasets.
2. Inspected row counts, column names, data types, nulls, duplicate IDs and status distributions.
3. Identified and removed 1,133 exact duplicate rows.
4. Excluded 917 test orders from business analysis.
5. Separated delivered, refunded and cancelled transactions by status.
6. Normalised city spelling variants, including Mumbai/Bombay, Bengaluru/Bangalore/BLR, Hyderabad/Hyd and Gurugram/Gurgaon.
7. Standardised timestamps to IST using `source_system` to distinguish UTC `legacy_pos` rows from local app timestamps.
8. Derived local order date, hour and time-period fields for day/night comparisons.
9. Matched refund records to original orders using the `-R` suffix convention.
10. Produced the cleaned delivered-order dataset used in subsequent analysis.

## 5. Final analytical dataset

The completed cleaned delivered-order dataset contains **316,981 delivered orders across the 16-week analysis period**.

The downstream dataset `delivered_post.csv` contains derived fields used in the analysis, including:

- `hour`
- `order_date`
- `time_period`
- `net_revenue`
- `rider_cost`
- `packaging_cost`
- `variable_cost`
- `on_time`

This dataset supports the business questions, unit economics, experiment analysis and dashboard.

## 6. Quality controls

The following checks should be retained in the notebook or reproducible cleaning script:

- Confirm duplicate removal and unique order identifiers.
- Confirm test records are excluded from the analytical delivered dataset.
- Confirm the final delivered-order count is 316,981.
- Check that city values contain only the canonical labels.
- Check that UTC-to-IST conversion is applied only to UTC source rows.
- Check that derived local hours and day/night classifications are consistent.
- Check refund-to-original-order matching and avoid double-counting refund rows as delivered orders.

## 7. Limitations and documentation notes

- The counts in this report describe the supplied project dataset and cleaning workflow.
- The 321,328 delivered, 10,128 refunded and 8,793 cancelled counts are raw status counts; the final analytical delivered count is after cleaning exclusions.
- Exact before/after counts for every individual transformation should be generated from the notebook if a fully auditable transformation log is required. Do not infer intermediate row counts by subtracting issue counts because duplicates, test flags and statuses may overlap.
- City standardisation should be implemented with an explicit mapping dictionary in the notebook so that the transformation is reproducible.
- Timezone handling should preserve the original timestamp and source-system field for auditability.

## 8. Outcome

M1 produced a standardised, deduplicated and time-normalised delivered-order dataset suitable for downstream business analysis. The cleaning decisions address the principal risks that could distort order counts, city comparisons, day/night metrics, refund rates and contribution-margin calculations.
