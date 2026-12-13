# Streamlit Guide

## Start the app

```bash
source .venv/bin/activate
python -m streamlit run app/main.py
```

The app loads the five files from `artifacts/`. It never trains a model. If a file is missing or cannot be loaded, the app shows a clear error message and the sidebar shows **Model Unavailable**.

## Tabs

**Prediction.** Fill the form and press **Generate Prediction**. The page shows the result card, the model score ring, the score for each class as bars, the patient overview, a CSV download of the result, and two "what if" charts. The charts recalculate the model score while one input (systolic pressure or age) changes and the other inputs stay fixed. They describe the model, not a medical effect. Predictions of the current browser session are listed at the bottom. They are not saved on the server.

**Model Performance.** Test metrics, bar chart, confusion matrix, per-class table and the model comparison on validation data. The comparison reads `reports/results/validation_comparison.json`.

**Feature Importance.** Permutation importance from `reports/results/permutation_importance.csv`.

**About and Limitations.** Method, dataset numbers, model details and limitations.

## Input checks

- Age must be between 18 and 100 and height and weight must be positive.
- The systolic pressure must be higher than the diastolic pressure. Otherwise the app shows an error and does not predict.
- The model is trained on 11 inputs in a fixed order. The order comes from `artifacts/feature_schema.json`.

## About the gender field

The dataset stores gender as a code (1 or 2) and does not document which is which. The app shows 1 as Female and 2 as Male. This is an assumption. The help icon next to the field says so.

## Files the app reads

| File | Used for |
|---|---|
| `artifacts/cardio_model.joblib` | The fitted pipeline |
| `artifacts/feature_schema.json` | Input names and order |
| `artifacts/model_metrics.json` | Test metrics and confusion matrix |
| `artifacts/model_metadata.json` | Model name, library versions |
| `artifacts/training_summary.json` | Rows, split sizes, cleaning limits |
| `reports/results/validation_comparison.json` | Model comparison chart |
| `reports/results/permutation_importance.csv` | Importance chart |

## Version rule

Install the scikit-learn version that is written in `artifacts/model_metadata.json`. This project pins `scikit-learn==1.6.1`.
