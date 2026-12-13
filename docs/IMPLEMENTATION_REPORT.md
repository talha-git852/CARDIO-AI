# Implementation Report

**Workspace findings:** The workspace had no source project or CSV. Host environment is Python 3.10.12 through `python3`; `python` is not installed. No dataset statistics, model artifacts, or performance values have been created.

## Phase status

| Phase | Name | Implemented work | Checks / outstanding | Status |
|---|---|---|---|---|
| 1 | Setup and environment | Folder layout, requirements, config, environment checker, README | Python version and package versions inspected; Streamlit absent | Code Checked |
| 2 | Dataset research and audit | Delimiter-aware loader, schema/target validation, factual audit writer, data dictionary | No real CSV to audit; source data required | Blocked |
| 3 | EDA | Audit summaries and notebook shell; figure destinations established | Target plots and written findings await real CSV; notebook unexecuted | Pending Testing |
| 4 | Cleaning, preprocessing and splitting | Age conversion, categorical/numeric pipeline, stratified 70/15/15 split, seed 42 | Software preprocessing tested on synthetic fixture only; real split counts pending | Code Checked |
| 5 | Baselines | Logistic Regression, Decision Tree, KNN and reusable validation comparison | No real baseline metrics without CSV | Pending Testing |
| 6 | Advanced models and tuning | Random Forest, Extra Trees, calibrated Linear SVM; optional dependency omitted | No real cross-validation/tuning results; advanced training pending | Pending Testing |
| 7 | Selection and evaluation | Validation F1 selection, test metrics, confusion/ROC/PR plotting | No test result until actual training | Pending Testing |
| 8 | Explainable AI | Permutation importance using full pipeline and validation inputs | No importance values or plots until actual training | Pending Testing |
| 9 | Export/versioning | Complete pipeline export, JSON schema/metadata/metrics/summary, reload prediction, ZIP, checker | Cannot create valid artifacts without training | Pending Testing |
| 10 | Streamlit frontend | Seven pages, prominent disclaimer, dynamic schema-based prediction controls, metrics/importance placeholders | Streamlit not installed; UI startup not verified | Code Checked |
| 11 | Integration and tests | Artifact loading errors/version-compatible metadata structure, input validation, pytest suite | Seven unit tests passed; trained artifact tests and Streamlit integration pending | Code Checked |
| 12 | Documentation/presentation/viva | Guides, methodology, limitations, outline, viva notes, report | Real findings and screenshots intentionally pending | Implemented |

## Verification actually performed

- `python3 scripts/check_environment.py`: succeeded. Python 3.10.12; NumPy 1.26.4, pandas 1.3.5, scikit-learn 1.7.2, joblib 1.6.0, matplotlib 3.5.1, pytest 6.2.5; Streamlit is not installed.
- `python3 -m compileall -q src app scripts tests`: succeeded.
- Default pytest invocation failed before collection because the system pytest installation auto-loaded an incompatible AnyIO plugin (`_pytest.scope` missing). Running with plugin autoload disabled succeeded: `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q` → **7 passed**, 4 pandas/NumPy deprecation warnings.
- At the time of the first scaffold, no Kaggle execution had occurred. This has since changed: see the update at the end of this file.

## Issues to resolve / next stage

1. Place the authentic source CSV at `data/raw/cardio_train.csv` and inspect the generated audit; confirm actual schema, units, codes, duplicate handling and plausibility rules.
2. Upload both project code and CSV as Kaggle inputs, execute `notebooks/CARDIO_AI_Kaggle_Train.ipynb`, and inspect every output. Change marked paths if Kaggle input names differ.
3. Download the generated ZIP and extract its five files into `artifacts/`.
4. Install `requirements.txt` in a clean environment, run `python scripts/check_artifacts.py` and pytest, then launch Streamlit and complete artifact-dependent integration tests.
5. After the real run, add actual EDA figures/observations, comparison results, test metrics, exclusion report, and explanation interpretation. Do not claim clinical validity.

## Update (12 December 2026)

- The Kaggle notebook was executed on the real dataset (70,000 rows). Impossible records were removed with documented limits (1,385 rows), leaving 68,615 rows, split 48,030 / 10,292 / 10,293.
- Random Forest was selected by validation F1 (0.7205). Final test result: accuracy 0.7333, precision 0.7455, recall 0.6999, F1 0.7220, ROC-AUC 0.7978.
- The five artifact files were exported and downloaded. The app is a single page (`app/main.py`) with four tabs: Prediction, Model Performance, Feature Importance, About and Limitations. The first scaffold had separate pages.
- The saved model requires scikit-learn 1.6.1 (pinned in `requirements.txt`).
