# Kaggle Guide

## What the notebook does

`notebooks/CARDIO_AI_Kaggle_Train.ipynb` runs the whole workflow in one session, because separate Kaggle notebooks do not share their working folder.

| Step | What happens |
|---|---|
| 0 | Finds the code and the CSV, copies the project to `/kaggle/working/CARDIO-AI` (input folders are read-only), prints library versions |
| 1 | Loads the CSV, validates the columns and the target, writes the audit file |
| 2 | Charts of the target and the numeric columns |
| 3 | Removes impossible records with fixed limits and saves the removed rows |
| 4 | Prepares the 11 inputs and makes the 70/15/15 stratified split (seed 42) |
| 5 | Trains six models and compares them on the validation data |
| 6 | Small RandomizedSearchCV on Random Forest (validation data only) |
| 7 | Selects the model with the highest validation F1 |
| 8 | Evaluates the selected model once on the test data |
| 9 | Permutation importance |
| 10 | Exports the model files and creates the ZIP |
| 11 | Checks the exported files |

## Before you run

1. Attach two inputs: the project code dataset and the Cardiovascular Disease dataset.
2. No GPU or internet is needed.
3. Step 0 finds `src/config.py` and `cardio_train.csv` by searching `/kaggle/input`. If your CSV has a different name, change the file name in the `csv_files` line of Step 0.

## Settings you can change

- `APPLY_CLEANING` (Step 3): `False` trains on the raw rows.
- `LIMITS` (Step 3): the plausible ranges for height, weight and blood pressure.
- `RUN_TUNING` (Step 6): `False` skips the tuning step.

## After the run

Download `cardio_ai_artifacts.zip` from the Output panel. It contains the five files that the app needs. Write down the library versions printed in Step 0. The same versions must be installed on the computer that runs the app.

Do not copy numbers from the documents. Use the numbers that your own run prints.
