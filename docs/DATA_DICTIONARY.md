# Data Dictionary

Checked against the real file `cardio_train.csv` (70,000 rows). `id` is an identifier and is excluded from the inputs.

| Field | Meaning and units | Kind | Range in the file | Use in the model |
|---|---|---|---|---|
| id | Row identifier | Identifier | 0 to 99,999 | Excluded |
| age | Age in days in the file. The app uses years | Numeric | 10,798 to 23,713 days | Converted to years, median imputation, standard scaling |
| gender | Code 1 or 2. The meaning is not documented. The app shows 1 as Female and 2 as Male, which is an assumption | Categorical code | 1 to 2 | One-hot encoding |
| height | Height in cm | Numeric | 55 to 250 | Cleaning limit 120 to 220, then scaling |
| weight | Weight in kg | Numeric | 10 to 200 | Cleaning limit 30 to 200, then scaling |
| ap_hi | Systolic blood pressure | Numeric | -150 to 16,020 | Cleaning limit 70 to 250, then scaling |
| ap_lo | Diastolic blood pressure | Numeric | -70 to 11,000 | Cleaning limit 40 to 200, then scaling |
| cholesterol | 1 normal, 2 above normal, 3 well above normal | Categorical code | 1 to 3 | One-hot encoding |
| gluc | 1 normal, 2 above normal, 3 well above normal | Categorical code | 1 to 3 | One-hot encoding |
| smoke | 0 no, 1 yes | Binary code | 0 to 1 | One-hot encoding |
| alco | 0 no, 1 yes | Binary code | 0 to 1 | One-hot encoding |
| active | 0 no, 1 yes | Binary code | 0 to 1 | One-hot encoding |
| cardio | Target: 0 no disease recorded, 1 disease recorded | Binary target | 0 to 1 | Never an input |
