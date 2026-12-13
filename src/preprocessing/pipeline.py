"""Leakage-safe preprocessing and reproducible splitting."""
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from src.config import RAW_FEATURES, NUMERICAL_FEATURES, CATEGORICAL_FEATURES, RANDOM_SEED

def prepare_features(frame):
    # The public data commonly stores age in days; convert after verifying values look like days.
    result = frame[RAW_FEATURES].copy()
    if result["age"].median() > 365:
        result["age"] = result["age"] / 365.25
    return result

def make_preprocessor():
    numeric = Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())])
    categorical = Pipeline([("imputer", SimpleImputer(strategy="most_frequent")), ("onehot", OneHotEncoder(handle_unknown="ignore"))])
    return ColumnTransformer([("numeric", numeric, NUMERICAL_FEATURES), ("categorical", categorical, CATEGORICAL_FEATURES)])

def split_data(X, y):
    X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=.30, stratify=y, random_state=RANDOM_SEED)
    X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=.50, stratify=y_temp, random_state=RANDOM_SEED)
    return X_train, X_val, X_test, y_train, y_val, y_test
