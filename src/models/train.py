"""Train baseline and practical advanced classifiers."""
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV
from src.config import RANDOM_SEED
from src.preprocessing.pipeline import make_preprocessor

def candidate_models():
    return {
      "Logistic Regression": LogisticRegression(max_iter=1000),
      "Decision Tree": DecisionTreeClassifier(max_depth=8,random_state=RANDOM_SEED),
      "KNN": KNeighborsClassifier(n_neighbors=15),
      "Random Forest": RandomForestClassifier(n_estimators=150,min_samples_leaf=3,n_jobs=-1,random_state=RANDOM_SEED),
      "Extra Trees": ExtraTreesClassifier(n_estimators=150,min_samples_leaf=3,n_jobs=-1,random_state=RANDOM_SEED),
      "Linear SVM": CalibratedClassifierCV(LinearSVC(random_state=RANDOM_SEED),cv=3)
    }

def make_pipeline(estimator):
    return Pipeline([("preprocessing",make_preprocessor()),("classifier",estimator)])
