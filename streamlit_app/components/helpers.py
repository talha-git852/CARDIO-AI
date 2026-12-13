import json, joblib
import pandas as pd
import streamlit as st
from src.config import ARTIFACT_DIR, REPORT_DIR
REQUIRED=["cardio_model.joblib","model_metadata.json","feature_schema.json","model_metrics.json","training_summary.json"]


def _read(name):
    return json.loads((ARTIFACT_DIR/name).read_text())


@st.cache_resource(show_spinner="Loading model…")
def _load():
    missing=[n for n in REQUIRED if not (ARTIFACT_DIR/n).is_file()]
    if missing: return None,None,None,"Training and integration are pending. Missing: "+", ".join(missing)
    try:
        model=joblib.load(ARTIFACT_DIR/REQUIRED[0]); schema=_read(REQUIRED[2]); metrics=_read(REQUIRED[3])
        return model,schema,metrics,None
    except Exception as exc:
        trained=_read(REQUIRED[1]).get("library_versions",{}).get("scikit_learn","?")
        try:
            import sklearn; have=sklearn.__version__
        except Exception: have="not installed"
        hint=f" The model was trained with scikit-learn {trained} but this environment has {have}. Fix: pip install scikit-learn=={trained}" if trained!=have else ""
        return None,None,None,f"Artifacts could not be loaded: {exc}.{hint}"


def load_artifacts():
    return _load()


@st.cache_data(show_spinner=False)
def load_metadata():
    """Model name, selection rule, creation time and library versions."""
    path = ARTIFACT_DIR / REQUIRED[1]
    return _read(REQUIRED[1]) if path.is_file() else {}


@st.cache_data(show_spinner=False)
def load_summary():
    """Rows, cleaning limits, seed and split sizes of the training run."""
    path = ARTIFACT_DIR / REQUIRED[4]
    return _read(REQUIRED[4]) if path.is_file() else {}


@st.cache_data(show_spinner=False)
def load_comparison():
    """Validation comparison table saved from the Kaggle run (None if missing)."""
    path = REPORT_DIR / "results" / "validation_comparison.json"
    return pd.DataFrame(json.loads(path.read_text())) if path.is_file() else None


@st.cache_data(show_spinner=False)
def load_importance():
    """Permutation importance saved from the Kaggle run (None if missing)."""
    path = REPORT_DIR / "results" / "permutation_importance.csv"
    return pd.read_csv(path) if path.is_file() else None
