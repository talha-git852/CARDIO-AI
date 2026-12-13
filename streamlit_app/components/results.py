from datetime import datetime
import pandas as pd
import streamlit as st
from streamlit_app.components import prediction as P
from streamlit_app.components.charts import what_if_chart

DISEASE_TITLE = "Cardiovascular Disease Predicted"
NO_DISEASE_TITLE = "No Cardiovascular Disease Predicted"


def make_result(model, schema, values, gender_label):
    """Run the model once and keep everything the result section needs."""
    predicted_class, score = P.predict_one(model, schema, values)
    if predicted_class not in (0, 1) or not 0 <= score <= 1:
        raise ValueError("The model returned an invalid prediction.")
    return {
        "values": values,
        "gender_label": gender_label,
        "predicted_class": predicted_class,
        "score_class_1": score,
        "bmi": P.bmi(values["height"], values["weight"]),
    }


def add_to_history(result):
    """Keep a short list of predictions for this browser session only."""
    values = result["values"]
    history = st.session_state.setdefault("history", [])
    history.append({
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Age": values["age"],
        "Blood pressure": f'{values["ap_hi"]}/{values["ap_lo"]}',
        "Cholesterol": P.LEVELS[values["cholesterol"]],
        "Predicted class": result["predicted_class"],
        "Model score (class 1)": round(result["score_class_1"], 3),
    })
    del history[:-20]


def _result_card(predicted_class):
    positive = predicted_class == 1
    css = "result-pos" if positive else "result-neg"
    icon = "!" if positive else "✓"
    title = DISEASE_TITLE if positive else NO_DISEASE_TITLE
    kind = "disease category" if positive else "non-disease category"
    st.html(f"""
    <div class="result {css}">
        <div class="result-top"><span>{icon}</span>YOUR RESULT</div>
        <div class="result-title">{title}</div>
        <div class="result-text">The system has predicted the {kind} for the information you provided.</div>
    </div>
    """)


def _indicator_cards(result):
    positive = result["predicted_class"] == 1
    color = "#B83250" if positive else "#21845B"
    score = result["score_class_1"] if positive else 1 - result["score_class_1"]
    percent = score * 100
    label = "Disease Predicted" if positive else "No Disease Predicted"
    st.html(f"""
    <div class="grid-2">
        <div class="card donut-wrap">
            <div class="donut" style="background: conic-gradient({color} 0% {percent:.2f}%, #EEE9EB {percent:.2f}% 100%);">
                <div class="donut-inner">
                    <div class="donut-number">{percent:.1f}%</div>
                    <div class="donut-label">Model Score</div>
                </div>
            </div>
            <div class="card-title" style="margin-bottom:6px;">Result Overview</div>
            <div class="muted">Score for the predicted class</div>
        </div>
        <div class="card">
            <div class="card-title">Result Details</div>
            <div class="detail-name">Prediction</div>
            <div class="detail-value" style="color:{color};">{label}</div>
            <div class="detail-line"></div>
            <div class="detail-name">Model Score</div>
            <div class="detail-big">{percent:.2f}%</div>
            <div class="note">This is the model score for the predicted class. It is not a confirmed medical probability or a doctor's diagnosis.</div>
        </div>
    </div>
    """)


def _class_bars(score_class_1):
    rows = [("No disease recorded (class 0)", 1 - score_class_1, "#21845B"),
            ("Disease recorded (class 1)", score_class_1, "#B83250")]
    html = ""
    for name, value, color in rows:
        html += (f'<div class="bar-row"><div class="bar-name">{name}</div>'
                 f'<div class="bar-track"><div class="bar-fill" style="width:{value * 100:.1f}%; background:{color};"></div></div>'
                 f'<div class="bar-value">{value * 100:.1f}%</div></div>')
    st.html(f'<div class="card"><div class="card-title">Model score for each class</div>{html}'
            '<div class="muted">The two scores add up to 100 percent.</div></div>')


def _overview(result):
    v = result["values"]
    items = [
        ("Age", f'{v["age"]} years'), ("Gender", result["gender_label"]),
        ("Height", f'{v["height"]} cm'), ("Weight", f'{v["weight"]:.1f} kg'),
        ("BMI", f'{result["bmi"]:.1f}'), ("Blood Pressure", f'{v["ap_hi"]}/{v["ap_lo"]} mmHg'),
        ("Cholesterol", P.LEVELS[v["cholesterol"]]), ("Blood Glucose", P.LEVELS[v["gluc"]]),
        ("Smoking", P.YESNO[v["smoke"]]), ("Alcohol", P.YESNO[v["alco"]]),
        ("Physical Activity", P.YESNO[v["active"]]),
    ]
    cards = "".join(f'<div class="kv"><div class="kv-name">{n}</div><div class="kv-value">{x}</div></div>' for n, x in items)
    st.html(f'<div class="kv-grid">{cards}</div>')


def _what_if(model, schema, result):
    v = result["values"]
    st.markdown("### What if one input changes?")
    st.caption("The model score is recalculated while every other input stays the same. "
               "This shows how the model behaves. It does not show a medical effect.")
    col1, col2 = st.columns(2)
    with col1:
        grid = list(range(90, 201, 5))
        scores = P.sweep(model, schema, v, "ap_hi", grid)
        what_if_chart(grid, scores, v["ap_hi"], result["score_class_1"], "Systolic pressure (mmHg)")
    with col2:
        grid = list(range(30, 71, 2))
        scores = P.sweep(model, schema, v, "age", grid)
        what_if_chart(grid, scores, v["age"], result["score_class_1"], "Age (years)")


def _download(result):
    row = dict(result["values"])
    row["predicted_class"] = result["predicted_class"]
    row["model_score_class_1"] = round(result["score_class_1"], 4)
    csv = pd.DataFrame([row]).to_csv(index=False).encode("utf-8")
    # on_click="ignore" keeps the result on the screen after the download
    st.download_button("⬇ Download this result (CSV)", csv, "cardio_ai_result.csv", "text/csv", on_click="ignore")


def show_results(model, schema, result):
    st.divider()
    st.markdown("## Your Results")
    st.caption("Here is the result based on the information you entered.")
    _result_card(result["predicted_class"])

    st.markdown("### Your Result Indicator")
    _indicator_cards(result)
    st.html('<div style="height:14px"></div>')
    _class_bars(result["score_class_1"])

    st.markdown("## Patient Overview")
    st.caption("A quick view of the information you provided.")
    _overview(result)
    st.html('<div style="height:10px"></div>')
    _download(result)

    st.divider()
    _what_if(model, schema, result)


def show_history():
    history = st.session_state.get("history", [])
    if not history:
        return
    with st.expander(f"Predictions in this session ({len(history)})"):
        st.caption("Kept only in this browser session. Nothing is saved on the server.")
        st.dataframe(pd.DataFrame(history), hide_index=True, width="stretch")
        if st.button("Clear history"):
            st.session_state["history"] = []
            st.rerun()
