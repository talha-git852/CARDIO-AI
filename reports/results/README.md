# Results files

These files hold the real results of the Kaggle run (seed 42, validation data only):

- `validation_comparison.json`: the model comparison table (Step 5 and Step 6 of the notebook).
- `permutation_importance.csv`: permutation importance on the validation data (Step 9).

The values were copied from the notebook output (rounded to four decimals). The exact files were also written by the notebook to `/kaggle/working/CARDIO-AI/reports/results/` on Kaggle. You can download them from the Output panel and replace these two files. The Streamlit app reads them for the Model Performance and Feature Importance tabs.

The test metrics are in `artifacts/model_metrics.json`.
