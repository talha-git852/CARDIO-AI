# CARDIO-AI

**Cardiovascular Disease Prediction Using Machine Learning** is an academic classification project. A model is trained on Kaggle, exported as five files, and shown in a local Streamlit app. The app only loads the saved model. It never trains a model.

> CARDIO-AI is an academic machine-learning demonstration only. It is not a clinically validated medical device. Its predictions must not be used to diagnose disease, rule out disease, decide treatment, or replace assessment by a qualified healthcare professional.

## What the project contains

| Part | Where | What it does |
|---|---|---|
| Training notebook | `notebooks/CARDIO_AI_Kaggle_Train.ipynb` | Checks and cleans the data, splits it, compares models, tests the best one, explains it and exports the model files |
| Business logic | `src/` | Data loading and validation, preprocessing pipeline, model training and comparison, evaluation, permutation importance |
| Web app | `app/main.py` and `app/components/` | One page with four tabs (see below) |
| Model files | `artifacts/` | The five exported files that the app loads |
| Results | `reports/results/` | Model comparison and feature importance from the Kaggle run |
| Tests | `tests/` | Pytest tests (7) |
| Docs | `docs/` | Guides, results, methodology, viva notes |

## The app

- **Prediction**: patient form, result card, model score ring, score for each class (bar chart), patient overview, CSV download of the result, "what if" charts (systolic pressure and age), and a list of predictions made in the current browser session.
- **Model Performance**: test metrics, bar chart, confusion matrix, per-class table, and the model comparison on validation data.
- **Feature Importance**: permutation importance chart and table.
- **About and Limitations**: how the model was built, dataset and training numbers, model details and limitations.

## Real results (Kaggle run, seed 42)

The data has 70,000 rows. After removing 1,385 impossible records, 68,615 rows were used and split 48,030 / 10,292 / 10,293. The selected model is a Random Forest (highest validation F1). On the untouched test data: accuracy 0.7333, precision 0.7455, recall 0.6999, F1 0.7220, ROC-AUC 0.7978. See [docs/RESULTS.md](docs/RESULTS.md).

## Quick start

Use **Python 3.11, 3.12 or 3.13**. The model was trained with scikit-learn 1.6.1, so that exact version is pinned in `requirements.txt`. Python 3.14 has no ready package for it and is not supported.

```bash
python3.11 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/check_artifacts.py  # prints: Artifacts are present and readable
python -m streamlit run app/main.py
```

Open http://localhost:8501 in the browser.

## Training again on Kaggle

Follow [docs/SETUP_GUIDE.md](docs/SETUP_GUIDE.md) for the short version or [docs/KAGGLE_GUIDE.md](docs/KAGGLE_GUIDE.md) for the details. After training, copy the five files from the downloaded ZIP into `artifacts/`.

## Dataset

[Cardiovascular Disease Dataset on Kaggle](https://www.kaggle.com/datasets/sulianova/cardiovascular-disease-dataset), file `cardio_train.csv` (semicolon separated). The target `cardio` is 0 (no disease recorded) or 1 (disease recorded). The original CSV is not included in this project.

## Documents

[Setup guide](docs/SETUP_GUIDE.md), [Kaggle guide](docs/KAGGLE_GUIDE.md), [Streamlit guide](docs/STREAMLIT_GUIDE.md), [Troubleshooting](docs/TROUBLESHOOTING.md), [Results](docs/RESULTS.md), [Dataset audit](docs/DATASET_AUDIT.md), [Data dictionary](docs/DATA_DICTIONARY.md), [Methodology](docs/METHODOLOGY.md), [Limitations](docs/LIMITATIONS.md), [Viva preparation](docs/VIVA_PREPARATION.md), [Presentation outline](docs/PRESENTATION_OUTLINE.md).

## Tests

```bash
python -m pytest
```
