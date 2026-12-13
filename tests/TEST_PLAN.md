# Integration test plan

Pytest covers schema and target checks, preprocessing and age conversion, feature order, input validation, and graceful missing-artifact handling (7 tests). Loading the real model and making a prediction was checked by hand with scikit-learn 1.6.1, the version used for training. Automated tests for model loading, prediction output and corrupted artifacts are still pending.
