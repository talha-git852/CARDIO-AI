# Presentation Outline

1. **Title and aim.** CARDIO-AI, an educational classifier with a Kaggle to Streamlit workflow.
2. **Problem and scope.** Predict the dataset label `cardio` from 11 simple inputs. Not a diagnosis.
3. **Dataset.** Kaggle Cardiovascular Disease Dataset, 70,000 rows, 13 columns, balanced target (35,021 and 34,979).
4. **Data problems found.** Blood pressure up to 16,020, height down to 55 cm, 24 duplicates ignoring id, age in days.
5. **Cleaning.** Fixed limits, 1,385 rows removed, 68,615 used. Show the rule table.
6. **Split and preprocessing.** 70/15/15 stratified, seed 42. Scaling and one-hot encoding inside the pipeline, fitted on training rows only.
7. **Models.** Six models plus a tuned Random Forest. Show the validation comparison chart.
8. **Selection.** Highest validation F1 gave Random Forest (0.7205). Mention the tuned model and why the rule was not changed.
9. **Final test.** Accuracy 0.7333, recall 0.6999, F1 0.7220, ROC-AUC 0.7978. Show the confusion matrix.
10. **Explanation.** Permutation importance: ap_hi first, then cholesterol and age.
11. **System.** Kaggle notebook, five exported files, Streamlit app with four tabs. Show the architecture in one picture.
12. **Live demo.** Enter a patient, show the result, the class bars and the what-if charts. Show the systolic and diastolic error.
13. **Limitations.** Accuracy about 73 percent, 30 percent of label 1 missed, unknown data collection, gender code assumption.
14. **Conclusion.** The full workflow works and the results are reproducible with seed 42. Future work: more inputs, other data, calibration.

Use only the numbers in `docs/RESULTS.md` or the numbers from your own new run.
