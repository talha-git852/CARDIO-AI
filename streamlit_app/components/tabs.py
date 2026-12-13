import pandas as pd
import streamlit as st
from streamlit_app.components.charts import (confusion_matrix_chart, metrics_bar_chart, comparison_bar_chart,
                                   importance_bar_chart, split_bar_chart)
from streamlit_app.components.style import disclaimer
from streamlit_app.components.helpers import load_metadata, load_summary, load_comparison, load_importance

DATASET_URL = "https://www.kaggle.com/datasets/sulianova/cardiovascular-disease-dataset"


def performance_tab(metrics):
    meta = load_metadata()
    st.markdown("## Model Performance")
    st.caption(f"Selected model: {meta.get('selected_model', 'unknown')} (highest validation F1). "
               "The numbers below come from the test data, which was used only once.")

    names = {"accuracy": "Accuracy", "precision": "Precision", "recall": "Recall", "f1": "F1-score", "roc_auc": "ROC-AUC"}
    columns = st.columns(len(names))
    for column, (key, label) in zip(columns, names.items()):
        column.metric(label, f"{metrics[key]:.3f}")

    left, right = st.columns(2)
    with left:
        st.markdown("### Test scores")
        metrics_bar_chart({label: metrics[key] for key, label in names.items()})
    with right:
        st.markdown("### Confusion matrix")
        confusion_matrix_chart(metrics["confusion_matrix"])

    tn, fp = metrics["confusion_matrix"][0]
    fn, tp = metrics["confusion_matrix"][1]
    st.caption(f"Actual 0 means no disease recorded and actual 1 means disease recorded. "
               f"False positives: {fp:,}. False negatives: {fn:,}. The model missed about "
               f"{fn / (fn + tp) * 100:.0f} percent of the records labelled 1.")

    report = metrics.get("classification_report", {})
    rows = [{"Class": name, "Precision": round(report[key]["precision"], 3), "Recall": round(report[key]["recall"], 3),
             "F1-score": round(report[key]["f1-score"], 3), "Records": int(report[key]["support"])}
            for key, name in (("0", "0 (no disease recorded)"), ("1", "1 (disease recorded)")) if key in report]
    if rows:
        st.markdown("### Per-class results")
        st.dataframe(pd.DataFrame(rows).style.format({"Precision": "{:.3f}", "Recall": "{:.3f}", "F1-score": "{:.3f}"}),
                     hide_index=True, width="stretch")

    table = load_comparison()
    if table is not None:
        st.markdown("### Model comparison (validation data)")
        st.caption("All models were trained on the same training rows and compared on the validation rows. "
                   "The selected model is highlighted. Train accuracy next to accuracy shows overfitting.")
        metric = st.selectbox("Metric", ["f1", "accuracy", "roc_auc"], format_func=lambda m: {"f1": "F1-score", "accuracy": "Accuracy", "roc_auc": "ROC-AUC"}[m])
        comparison_bar_chart(table, metric, meta.get("selected_model"))
        numbers = [c for c in table.columns if c != "model"]
        st.dataframe(table.style.format({c: "{:.4f}" for c in numbers}), hide_index=True, width="stretch")


def importance_tab():
    st.markdown("## Feature Importance")
    st.caption("Permutation importance on the validation data: each input is shuffled and the drop in F1 is measured.")
    table = load_importance()
    if table is None:
        st.info("The file reports/results/permutation_importance.csv was not found.")
        return
    left, right = st.columns([1.4, 1])
    with left:
        importance_bar_chart(table)
    with right:
        st.dataframe(table.style.format({"importance_mean": "{:.4f}", "importance_std": "{:.4f}"}),
                     hide_index=True, width="stretch", height="content")
    st.info("A bigger bar means the model relies more on that input. This describes the model only. "
            "It does not show that the input causes disease. The thin lines show the spread over repeated shuffles. "
            "When the line is as long as the bar, the effect cannot be told apart from zero.")


def about_tab():
    meta = load_metadata()
    summary = load_summary()
    st.markdown("## About CARDIO-AI")
    st.markdown(
        "CARDIO-AI is an academic machine-learning project. It trains classifiers on a public dataset "
        "and shows the selected model in this app. The app never trains a model. It only loads the saved one."
    )

    st.markdown("### How it works")
    st.html("""
    <ol class="step-list">
        <li>The dataset was checked and impossible records were removed with fixed limits.</li>
        <li>The data was split into train, validation and test parts with a fixed seed.</li>
        <li>Six models were compared on the validation part, and one tuned model was added.</li>
        <li>The model with the highest validation F1 was tested once on the test part.</li>
        <li>The complete pipeline (preprocessing and model) was saved and is loaded by this app.</li>
    </ol>
    """)

    st.markdown("### Dataset and training")
    cleaning = summary.get("cleaning", {})
    split = summary.get("split", {})
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Rows in file", f'{summary.get("dataset", {}).get("rows_in_file", 0):,}')
    col2.metric("Rows removed", f'{cleaning.get("rows_removed", 0):,}')
    col3.metric("Rows used", f'{cleaning.get("rows_used", 0):,}')
    col4.metric("Random seed", summary.get("seed", "-"))
    if split:
        split_bar_chart({"Train": split["train"], "Validation": split["validation"], "Test": split["test"]})
    st.caption(f"Source: [Cardiovascular Disease Dataset on Kaggle]({DATASET_URL}). The target column is cardio "
               "(0 = no disease recorded, 1 = disease recorded).")

    versions = meta.get("library_versions", {})
    if versions:
        st.markdown("### Model details")
        st.caption(f"Created: {meta.get('created_utc', '-')[:19].replace('T', ' ')} UTC. "
                   f"Selected by: {meta.get('selection_rule', '-')}. "
                   f"Libraries: scikit-learn {versions.get('scikit_learn')}, pandas {versions.get('pandas')}, "
                   f"numpy {versions.get('numpy')}, joblib {versions.get('joblib')}.")

    st.markdown("### Limitations")
    st.html("""
    <ol class="step-list">
        <li>The model score is a dataset-label score. It is not a medical probability or a diagnosis.</li>
        <li>The test accuracy is about 73 percent and about 30 percent of the records labelled 1 were missed.</li>
        <li>Only 11 simple inputs are used. Lab results, history or imaging are not part of the data.</li>
        <li>How the records were collected is not known, so the results may not hold for other people.</li>
        <li>The dataset stores gender as a code (1 or 2) without documentation. Showing 1 as Female is an assumption.</li>
        <li>Feature importance describes the model. It does not prove a medical cause.</li>
    </ol>
    """)

    disclaimer(
        "CARDIO-AI is an academic machine-learning demonstration only. "
        "It is not a clinically validated medical device. Its predictions must not be used to "
        "diagnose disease, rule out disease, decide treatment, or replace assessment by a "
        "qualified healthcare professional."
    )
