# Troubleshooting

These problems happened while building this project.

## `pip install` fails while building scikit-learn

Message: `Unknown compiler(s): cc, gcc, clang ...` while installing `scikit_learn-1.6.1.tar.gz`.

Cause: Python 3.14 has no ready package for scikit-learn 1.6.1, so pip tries to compile it.

Fix: use Python 3.11, 3.12 or 3.13.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If Python 3.11 is not installed, install it from your system package manager, or use `uv`:

```bash
pip install uv
uv venv --python 3.13 .venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

## `Artifacts could not be loaded` or an error about `_RemainderColsList`

Cause: the scikit-learn version on your computer is different from the one used for training.

Fix: install the version from `artifacts/model_metadata.json`:

```bash
pip install scikit-learn==1.6.1
```

## `ModuleNotFoundError: No module named 'app.components'`

Cause: a file named `app.py` inside the `app` folder hides the `app` package.

Fix: start the app with `python -m streamlit run app/main.py`. The entry file is `main.py`, and it adds the project root to the import path itself.

## `Missing model artifacts`

Cause: the five files are not inside `artifacts/`.

Fix: copy `cardio_model.joblib`, `model_metadata.json`, `feature_schema.json`, `model_metrics.json` and `training_summary.json` into `artifacts/`, then run `python scripts/check_artifacts.py`.

## The Model Performance tab does not show the comparison chart

Cause: `reports/results/validation_comparison.json` is missing. Copy it from the Kaggle output.

## Kaggle: `CARDIO-AI code not found` or `cardio_train.csv not found`

Cause: an input dataset is not attached, or the CSV has another name.

Fix: add both datasets with **Add Input**. If the CSV name is different, change it in Step 0.

## The app shows an old page after a code change

Press `R` in the browser or refresh the page. Streamlit reloads the code on its own.
