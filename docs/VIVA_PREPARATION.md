# Viva Preparation

- **What is classification?** Predicting a discrete label; here the dataset's `cardio` value 0 or 1.
- **Feature vs target?** Inputs X describe a row; target y is the label the model learns. `id` is excluded because it identifies a row, not health evidence.
- **What is EDA?** Summarizing and visualizing data before modelling to find structure, data issues and useful questions.
- **Outlier?** A value far from most observations; it may be an error or a real unusual case, so investigate instead of deleting automatically.
- **Correlation and causation?** Correlation is statistical co-movement; it does not show that one variable causes another.
- **Preprocessing?** Imputation fills missing inputs; scaling helps distance/linear models; one-hot encoding represents categories without pretending their codes are equally spaced.
- **Leakage?** Information from validation/test or future data influencing model fit; it makes evaluation overly optimistic.
- **Train/validation/test?** Fit on train, choose settings on validation, estimate final performance once on untouched test.
- **Logistic Regression?** A linear classifier that estimates class probability after a logistic transform.
- **Decision Tree?** A sequence of feature-based rules; deep trees can overfit.
- **KNN?** Predicts from nearby training rows; scaling matters because distance uses feature magnitudes.
- **Random Forest?** Many randomized trees vote, often reducing variance.
- **SVM?** Finds a separating boundary; a linear calibrated variant is used because kernel SVM can be slow at this dataset size.
- **XGBoost/boosting?** Sequentially adds trees to correct earlier errors; optional dependency and not required here.
- **Cross-validation/tuning?** Repeated train/validation folds compare candidate settings; only validation data participates.
- **Accuracy/precision/recall/F1?** Correct fraction; predicted positives that are true; actual positives found; balance of precision and recall.
- **ROC-AUC?** Ranking quality across thresholds when probability/score outputs support it.
- **Confusion matrix?** Counts true/false positives/negatives. False negative means the model predicts 0 for a row labeled 1; false positive predicts 1 for label 0. Neither is a clinical conclusion.
- **Permutation importance?** Shuffle one input and measure performance drop; model behaviour, not medical causation.
- **Why export a pipeline?** So preprocessing and prediction stay consistent; joblib serializes the fitted workflow.
- **How does Streamlit integrate?** It validates fields and loads the already trained artifact; it does not fit a model.
- **Dataset limitations?** Unknown collection context, noise, coding interpretation and population scope constrain generalization.

Roman Urdu reminder: Metrics model ki dataset par performance dikhate hain, kisi fard ki sehat ka faisla nahin.


## Questions about our own results

- **Which model did you select and why?** Random Forest, because it had the highest validation F1 (0.7205). The rule was fixed before the results. The tuned Random Forest had a slightly lower F1 (0.7164), so it was not selected.
- **What is your test result?** Accuracy 0.7333, precision 0.7455, recall 0.6999, F1 0.7220, ROC-AUC 0.7978. The test data was used once.
- **Why are the test and validation results so close?** The model did not overfit the validation data, and the test set was not used for any choice.
- **Is 73 percent good?** It is clearly above guessing (0.505). Six different models reached almost the same value, so the limit comes mostly from the data, which has only 11 simple inputs and possibly noisy labels.
- **What does recall 0.70 mean here?** About 30 percent of the records with label 1 were predicted as 0 (1,528 of 5,092).
- **Why did you remove rows?** The data had impossible values such as blood pressure 16,020. The limits are fixed rules, not learned from the data, so they do not leak test information. 1,385 rows (about 2 percent) were removed and listed in a file.
- **Why was the preprocessing inside a pipeline?** So the same scaling and encoding learned from the training rows are applied to every new input, and no test information is used.
- **What is the most important input?** ap_hi (systolic pressure), then cholesterol and age. This describes the model, not a medical cause.
- **Why can the weight importance not be trusted?** Its spread (0.0026) is larger than its value (0.0012), so it cannot be told apart from zero.
- **Why did you pin scikit-learn 1.6.1?** The model file was saved with that version. A different version may not load it.
- **What does the what-if chart show?** How the model score changes when one input changes and the others stay fixed. It shows model behaviour only.
- **What is a limitation you want to point out yourself?** The meaning of the gender code is not documented, so showing 1 as Female is an assumption.
