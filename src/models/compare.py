"""Train every candidate model and compare them on validation data."""
import pandas as pd
from .train import candidate_models, make_pipeline
from src.utils.metrics import calculate_metrics

def compare_models(X_train,y_train,X_val,y_val):
    models={}; rows=[]
    for name, estimator in candidate_models().items():
        model=make_pipeline(estimator); model.fit(X_train,y_train); models[name]=model
        rows.append({"model":name,**calculate_metrics(model,X_val,y_val),"train_accuracy":model.score(X_train,y_train)})
    return models,pd.DataFrame(rows).sort_values("f1",ascending=False)
