# Model Training Guide

Training is done in one Kaggle notebook: `notebooks/CARDIO_AI_Kaggle_Train.ipynb`. Run its cells from top to bottom. The notebook loads and checks the real CSV, removes impossible records using documented limits, splits the data (70/15/15, stratified, seed 42), compares candidate pipelines on validation data, selects the model with the highest validation F1, evaluates it once on the test data, computes permutation importance, exports the complete pipeline and the JSON files, reloads the saved model for a prediction check, and creates `cardio_ai_artifacts.zip`.

Do not describe any performance as real until the run completes on the real CSV. Inspect false positives and false negatives, and investigate suspiciously high scores.
