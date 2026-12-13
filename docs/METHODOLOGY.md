# Methodology

1. **Data check.** The CSV is read with the semicolon separator. The columns and the target values are validated. An audit file is written.
2. **Cleaning.** Records outside fixed plausible limits are removed (height 120 to 220 cm, weight 30 to 200 kg, ap_hi 70 to 250, ap_lo 40 to 200, ap_hi greater than ap_lo). Each rule has a count, and the removed rows are saved. The limits do not use the data, so they cannot leak test information. Duplicates are reported but not removed.
3. **Features.** The identifier `id` is excluded. The target is `cardio`. Age is divided by 365.25 when the median age is above 365 (days). Eleven inputs remain: age, gender, height, weight, ap_hi, ap_lo, cholesterol, gluc, smoke, alco, active.
4. **Split.** A stratified 70/15/15 split with seed 42 gives 48,030 train, 10,292 validation and 10,293 test rows.
5. **Preprocessing inside the pipeline.** Numeric columns: median imputation and standard scaling. Coded columns (gender, cholesterol, gluc, smoke, alco, active): most-frequent imputation and one-hot encoding with unknown categories ignored. The pipeline is fitted on the training rows only.
6. **Models.** Logistic Regression, Decision Tree (max depth 8), KNN (15 neighbours), Random Forest (150 trees, min leaf 3), Extra Trees (150 trees, min leaf 3) and a calibrated Linear SVM. A kernel SVM is not used because it is slow on this data size.
7. **Tuning.** RandomizedSearchCV (6 settings, 3-fold, scoring F1) on Random Forest, using the training rows only.
8. **Selection.** The model with the highest validation F1 is selected. The rule was fixed before the results.
9. **Final test.** The selected model is evaluated once on the test rows: accuracy, precision, recall, F1, ROC-AUC, confusion matrix.
10. **Explanation.** Permutation importance on the validation rows. It describes the model and does not show medical causes.
11. **Export.** The complete fitted pipeline and four JSON files are saved. The saved model is reloaded and used for one prediction as a check.
12. **App.** The Streamlit app validates the inputs, builds the input row in the saved feature order, and loads the pipeline. It never trains.

Roman Urdu: Imputation missing values ko bharta hai. Scaling numbers ko ek jaisi range mein lata hai. One-hot encoding codes ko alag columns banata hai. Pipeline ye sab qadam training data se seekh kar prediction par dobara lagati hai. Validation se model chuna jata hai aur test aakhir mein sirf ek baar chalta hai.
