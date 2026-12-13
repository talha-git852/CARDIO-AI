# Results (real Kaggle run)

All numbers come from one real run of `notebooks/CARDIO_AI_Kaggle_Train.ipynb` on Kaggle (seed 42). Library versions: scikit-learn 1.6.1, pandas 2.3.3, numpy 2.1.3, joblib 1.6.0.

## Data

| Item | Value |
|---|---|
| Rows in file | 70,000 |
| Rows removed by the plausibility limits | 1,385 |
| Rows used | 68,615 |
| Target counts after cleaning | class 0: 34,670, class 1: 33,945 |
| Train / validation / test | 48,030 / 10,292 / 10,293 |
| Share of class 1 in each part | 0.495 |

A model that always guesses the most common class reaches accuracy 0.505 on the validation data.

## Model comparison (validation data)

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC | Train accuracy |
|---|---|---|---|---|---|---|
| Random Forest | 0.7329 | 0.7469 | 0.6960 | 0.7205 | 0.7966 | 0.8239 |
| Extra Trees | 0.7312 | 0.7442 | 0.6958 | 0.7192 | 0.7990 | 0.7684 |
| Random Forest (tuned) | 0.7338 | 0.7573 | 0.6797 | 0.7164 | 0.8036 | 0.7580 |
| Linear SVM (calibrated) | 0.7294 | 0.7536 | 0.6732 | 0.7111 | 0.7950 | 0.7277 |
| Logistic Regression | 0.7281 | 0.7524 | 0.6714 | 0.7096 | 0.7952 | 0.7279 |
| KNN | 0.7197 | 0.7295 | 0.6889 | 0.7086 | 0.7791 | 0.7501 |
| Decision Tree | 0.7300 | 0.7670 | 0.6524 | 0.7051 | 0.7926 | 0.7418 |

The tuned Random Forest used `n_estimators` 200, `min_samples_leaf` 5 and `max_depth` 12 (cross-validated F1 on the training rows: 0.717). It overfits less (train accuracy 0.7580 against 0.8239) and has the best ROC-AUC, but its F1 is 0.004 lower. The selection rule was fixed before the results (highest validation F1), so the untuned Random Forest (150 trees, `min_samples_leaf` 3) was selected.

## Final test result (used once)

| Metric | Test | Validation |
|---|---|---|
| Accuracy | 0.7333 | 0.7329 |
| Precision | 0.7455 | 0.7469 |
| Recall | 0.6999 | 0.6960 |
| F1 | 0.7220 | 0.7205 |
| ROC-AUC | 0.7978 | 0.7966 |

| Confusion matrix | Predicted 0 | Predicted 1 |
|---|---|---|
| Actual 0 | 3,984 | 1,217 |
| Actual 1 | 1,528 | 3,564 |

Test and validation results are almost equal, so the model did not overfit the validation data. About 30 percent of the records labelled 1 were missed (1,528 of 5,092).

## Permutation importance (validation data)

| Feature | Mean drop in F1 | Std |
|---|---|---|
| ap_hi | 0.1258 | 0.0031 |
| cholesterol | 0.0276 | 0.0019 |
| age | 0.0238 | 0.0026 |
| active | 0.0064 | 0.0010 |
| ap_lo | 0.0039 | 0.0009 |
| height | 0.0026 | 0.0008 |
| alco | 0.0026 | 0.0003 |
| gender | 0.0016 | 0.0007 |
| weight | 0.0012 | 0.0026 |
| smoke | 0.0005 | 0.0006 |
| gluc | 0.0001 | 0.0011 |

For weight, smoke and gluc the spread is as large as the value, so their effect cannot be told apart from zero. These numbers describe the model. They do not show medical causes.

## Exported files

`cardio_model.joblib` (complete pipeline, about 100 MB), `feature_schema.json`, `model_metadata.json`, `model_metrics.json`, `training_summary.json`. The ZIP is 20.32 MB.
