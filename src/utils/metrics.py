"""Classification metrics shared by training and reporting."""
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix, classification_report

def calculate_metrics(model, X, y):
    pred = model.predict(X)
    result = {"accuracy": accuracy_score(y,pred), "precision": precision_score(y,pred,zero_division=0), "recall": recall_score(y,pred,zero_division=0), "f1": f1_score(y,pred,zero_division=0), "confusion_matrix": confusion_matrix(y,pred).tolist(), "classification_report": classification_report(y,pred,output_dict=True,zero_division=0)}
    if hasattr(model,"predict_proba"): result["roc_auc"] = roc_auc_score(y,model.predict_proba(X)[:,1])
    return result
