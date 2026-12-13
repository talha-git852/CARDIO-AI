import pandas as pd

FEATURES=["age","gender","height","weight","ap_hi","ap_lo","cholesterol","gluc","smoke","alco","active"]
LEVELS={1:"Normal",2:"Above normal",3:"Well above normal"}
YESNO={0:"No",1:"Yes"}


def build_input(values, feature_names):
    missing=set(feature_names)-set(values)
    extra=set(values)-set(feature_names)
    if missing or extra: raise ValueError(f"Input feature mismatch. Missing={sorted(missing)}, extra={sorted(extra)}")
    return pd.DataFrame([[values[name] for name in feature_names]],columns=feature_names)


def validate_input(values):
    if values["ap_hi"] <= values["ap_lo"]: raise ValueError("Systolic pressure must be higher than diastolic pressure.")
    if not 18 <= values["age"] <= 100: raise ValueError("Age must be between 18 and 100 years.")
    if values["height"] <= 0 or values["weight"] <= 0: raise ValueError("Height and weight must be positive.")


def bmi(height_cm, weight_kg):
    return weight_kg/((height_cm/100)**2)


def predict_one(model, schema, values):
    validate_input(values)
    row=build_input(values,schema.get("feature_order",FEATURES))
    score=float(model.predict_proba(row)[0][1]) if hasattr(model,"predict_proba") else float(model.predict(row)[0])
    return int(score>=0.5),score


def sweep(model, schema, values, feature, grid):
    """Model score (class 1) when one input changes and all others stay the same."""
    order = schema.get("feature_order", FEATURES)
    rows = []
    for value in grid:
        row = dict(values)
        row[feature] = value
        # Keep the diastolic pressure below the systolic pressure
        if feature == "ap_hi":
            row["ap_lo"] = min(row["ap_lo"], value - 1)
        rows.append([row[name] for name in order])
    return model.predict_proba(pd.DataFrame(rows, columns=order))[:, 1]
