import sys
from pathlib import Path

# Put the project root first so that 'app' and 'src' import correctly
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st

from streamlit_app.components.helpers import load_artifacts
from streamlit_app.components.style import inject_css, hero
from streamlit_app.components.sidebar import render_sidebar
from streamlit_app.components.form import patient_form
from streamlit_app.components.results import make_result, add_to_history, show_results, show_history
from streamlit_app.components.tabs import performance_tab, importance_tab, about_tab

st.set_page_config(
    page_title="CARDIO-AI | Patient Prediction",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_css()

# Load the saved model, the feature schema and the test metrics
model, schema, metrics, error = load_artifacts()

render_sidebar(error)
hero("CARDIO-AI", "Cardiovascular Disease Prediction System — an intelligent workspace for patient health assessment.")

if error:
    st.error(f"Model loading failed: {error}")
    st.stop()

tab_predict, tab_performance, tab_importance, tab_about = st.tabs(
    ["Prediction", "Model Performance", "Feature Importance", "About and Limitations"]
)

with tab_predict:
    st.markdown("## Patient Assessment")
    st.caption("Complete the patient information below to generate your result.")
    submitted, values, gender_label = patient_form()

    if submitted:
        try:
            # The result is kept in the session so it stays on the screen after other clicks
            st.session_state["result"] = make_result(model, schema, values, gender_label)
            add_to_history(st.session_state["result"])
        except ValueError as exc:
            st.session_state.pop("result", None)
            st.error(str(exc))
        except Exception as exc:
            st.session_state.pop("result", None)
            st.error(f"Prediction failed: {exc}")

    if "result" in st.session_state:
        show_results(model, schema, st.session_state["result"])
    show_history()

with tab_performance:
    performance_tab(metrics)

with tab_importance:
    importance_tab()

with tab_about:
    about_tab()
