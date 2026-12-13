"""Create a factual dataset audit without modifying source data."""
from pathlib import Path
from .loader import load_dataset
from .validation import validate_schema, validate_target

def audit_dataset(path, output_path):
    frame = load_dataset(path)
    validate_schema(frame); validate_target(frame["cardio"])
    lines = ["# Dataset audit", "", "Status: audit generated from supplied file; interpret figures from below.", "", f"File: `{Path(path).name}`", f"Rows: {len(frame)}", f"Columns: {len(frame.columns)}", "", "## Data types", frame.dtypes.to_string(), "", "## Missing values", frame.isna().sum().to_string(), "", f"Duplicate rows: {int(frame.duplicated().sum())}", f"Duplicate identifiers: {int(frame['id'].duplicated().sum()) if 'id' in frame else 'not available'}", "", "## Target distribution", frame.cardio.value_counts(dropna=False).sort_index().to_string(), "", "## Descriptive statistics", frame.describe(include="all").to_string(), "", "## Review flags", "Inspect age/height/weight/blood pressure extrema and rows with ap_lo > ap_hi. No rows are removed automatically."]
    Path(output_path).write_text("\n".join(lines), encoding="utf-8")
    return frame
