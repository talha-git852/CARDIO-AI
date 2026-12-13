"""Schema, target and feature checks."""
EXPECTED_COLUMNS = {"id", "age", "gender", "height", "weight", "ap_hi", "ap_lo", "cholesterol", "gluc", "smoke", "alco", "active", "cardio"}

def validate_schema(frame):
    missing = EXPECTED_COLUMNS - set(frame.columns)
    if missing:
        raise ValueError(f"Missing expected columns: {sorted(missing)}")
    if "cardio" not in frame.columns:
        raise ValueError("Target column cardio is missing")
    return True

def validate_target(target):
    values = set(target.dropna().unique())
    if not values or not values <= {0, 1}:
        raise ValueError(f"cardio must contain only 0/1 values; found {values}")
    if target.isna().any():
        raise ValueError("cardio contains missing values")
    return True
