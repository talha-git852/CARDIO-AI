"""Check presence and readability of required artifact metadata."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; REQUIRED=["cardio_model.joblib","model_metadata.json","feature_schema.json","model_metrics.json","training_summary.json"]
def check(directory=ROOT/"artifacts"):
    missing=[name for name in REQUIRED if not (directory/name).is_file()]
    if missing: raise FileNotFoundError("Missing model artifacts: "+", ".join(missing))
    for name in REQUIRED[1:]: json.loads((directory/name).read_text(encoding="utf-8"))
    import joblib; model=joblib.load(directory/REQUIRED[0])
    if not hasattr(model,"predict"): raise ValueError("Loaded pipeline has no predict method")
    return True
if __name__=="__main__":
    try: check(); print("Artifacts are present and readable")
    except Exception as exc: raise SystemExit(str(exc))
