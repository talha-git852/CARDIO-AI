"""Final one-time evaluation and plots."""
from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay, RocCurveDisplay, PrecisionRecallDisplay
from src.utils.metrics import calculate_metrics

def evaluate_final(model,X_test,y_test,figure_dir):
    metrics=calculate_metrics(model,X_test,y_test); figure_dir=Path(figure_dir); figure_dir.mkdir(parents=True,exist_ok=True)
    ConfusionMatrixDisplay.from_estimator(model,X_test,y_test); plt.tight_layout(); plt.savefig(figure_dir/"confusion_matrix.png"); plt.close()
    if hasattr(model,"predict_proba"):
        RocCurveDisplay.from_estimator(model,X_test,y_test); plt.tight_layout(); plt.savefig(figure_dir/"roc_curve.png"); plt.close()
        PrecisionRecallDisplay.from_estimator(model,X_test,y_test); plt.tight_layout(); plt.savefig(figure_dir/"precision_recall.png"); plt.close()
    return metrics
