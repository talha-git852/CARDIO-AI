import streamlit as st
from streamlit_app.components import prediction as P

GENDER_HELP = (
    "In the dataset gender is a numeric code (1 or 2) and its documentation does not say which is which. "
    "This app shows 1 as Female and 2 as Male, which is an assumption."
)


def patient_form():
    """Show the input form. Returns (submitted, values, gender_label)."""
    with st.form("prediction_form"):
        st.markdown("### 01 · Personal Information")
        st.caption("Basic personal and body measurements.")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            age = st.number_input("Age (years)", min_value=18, max_value=100, value=35, step=1)
        with col2:
            gender_label = st.selectbox("Gender", options=["Female", "Male"], help=GENDER_HELP)
        with col3:
            height = st.number_input("Height (cm)", min_value=100, max_value=250, value=168, step=1)
        with col4:
            weight = st.number_input("Weight (kg)", min_value=25.0, max_value=300.0, value=65.0, step=0.5)

        st.divider()
        st.markdown("### 02 · Blood Pressure")
        st.caption("Enter blood pressure readings in mmHg.")
        col1, col2 = st.columns(2)
        with col1:
            ap_hi = st.number_input("Upper Blood Pressure (Systolic)", min_value=50, max_value=300, value=120, step=1)
        with col2:
            ap_lo = st.number_input("Lower Blood Pressure (Diastolic)", min_value=30, max_value=200, value=80, step=1)

        st.divider()
        st.markdown("### 03 · Health Information")
        st.caption("Select the patient's health levels.")
        col1, col2 = st.columns(2)
        with col1:
            cholesterol = st.selectbox("Cholesterol Level", options=[1, 2, 3], format_func=lambda v: P.LEVELS[v])
        with col2:
            gluc = st.selectbox("Blood Glucose Level", options=[1, 2, 3], format_func=lambda v: P.LEVELS[v])

        st.divider()
        st.markdown("### 04 · Lifestyle Information")
        st.caption("Lifestyle habits and physical activity.")
        col1, col2, col3 = st.columns(3)
        with col1:
            smoke = st.selectbox("Smoking", options=[0, 1], format_func=lambda v: P.YESNO[v])
        with col2:
            alco = st.selectbox("Alcohol Consumption", options=[0, 1], format_func=lambda v: P.YESNO[v])
        with col3:
            active = st.selectbox("Physical Activity", options=[0, 1], format_func=lambda v: P.YESNO[v])

        st.divider()
        submitted = st.form_submit_button("🫀  Generate Prediction", type="primary", width="stretch")

    # Dataset gender code: 1 = Female and 2 = Male is an assumption (see the help text)
    values = {
        "age": age, "gender": 1 if gender_label == "Female" else 2, "height": height, "weight": weight,
        "ap_hi": ap_hi, "ap_lo": ap_lo, "cholesterol": cholesterol, "gluc": gluc,
        "smoke": smoke, "alco": alco, "active": active,
    }
    return submitted, values, gender_label
