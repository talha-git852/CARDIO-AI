# Dataset Audit

Source: [Cardiovascular Disease Dataset on Kaggle](https://www.kaggle.com/datasets/sulianova/cardiovascular-disease-dataset), file `cardio_train.csv`, read with the semicolon separator. The audit below comes from Step 1 and Step 3 of the Kaggle notebook. The original file was never changed.

## Structure

| Check | Result |
|---|---|
| Rows and columns | 70,000 rows, 13 columns (id, age, gender, height, weight, ap_hi, ap_lo, cholesterol, gluc, smoke, alco, active, cardio) |
| Missing values | 0 |
| Duplicate rows (all columns) | 0 |
| Duplicate rows (ignoring id) | 24 (kept and only documented) |
| Target `cardio` | only 0 and 1. Class 0: 35,021, class 1: 34,979 |

## Value ranges found

| Column | Minimum | Maximum | Comment |
|---|---|---|---|
| age | 10,798 | 23,713 | Days. Median 19,703. Converted to years by dividing by 365.25 |
| height | 55 | 250 | cm. Impossible low values exist |
| weight | 10 | 200 | kg. Impossible low values exist |
| ap_hi | -150 | 16,020 | Impossible values |
| ap_lo | -70 | 11,000 | Impossible values |
| gender, cholesterol, gluc | 1 | 2 or 3 | Codes. Gender meaning is not documented |
| smoke, alco, active | 0 | 1 | Codes |

## Cleaning rules (Step 3)

The limits are fixed rules, not learned from the data, so no test information is used.

| Rule | Records failing |
|---|---|
| height between 120 and 220 | 53 |
| weight between 30 and 200 | 7 |
| ap_hi between 70 and 250 | 229 |
| ap_lo between 40 and 200 | 1,012 |
| ap_hi greater than ap_lo | 1,236 |
| At least one rule (a record can fail several) | 1,385 |

Rows used for modelling: 68,615 (class 0: 34,670, class 1: 33,945). The removed rows are saved by the notebook in `reports/results/excluded_rows.csv` on Kaggle. Of the removed rows, 351 had cardio 0 and 1,034 had cardio 1, so the class balance moved slightly. The data is still close to balanced.

## Not checked

Near-duplicates, patient identifiers (the file has none except a row id), and how the records were collected. Patient-level splitting was not possible. A random stratified split was used.
