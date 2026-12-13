"""Permutation importance for the complete fitted pipeline."""
from sklearn.inspection import permutation_importance
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def explain(model,X,y,figure_dir):
    result=permutation_importance(model,X,y,n_repeats=5,random_state=42,scoring="f1",n_jobs=-1)
    table=pd.DataFrame({"feature":X.columns,"importance_mean":result.importances_mean,"importance_std":result.importances_std}).sort_values("importance_mean",ascending=False)
    ax=table.sort_values("importance_mean").plot.barh(x="feature",y="importance_mean",legend=False); ax.set_xlabel("Decrease in validation F1 after permutation"); ax.set_ylabel("Input feature"); plt.tight_layout(); Path(figure_dir).mkdir(parents=True,exist_ok=True); plt.savefig(Path(figure_dir)/"permutation_importance.png"); plt.close()
    return table
