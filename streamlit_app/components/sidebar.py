import streamlit as st


def render_sidebar(error):
    """Brand, section label, model status and a short description."""
    with st.sidebar:
        st.html("""
        <div class="sidebar-brand">
            <div class="sidebar-logo">🫀</div>
            <div class="sidebar-name">CARDIO-AI</div>
            <div class="sidebar-caption">Cardiovascular Intelligence</div>
        </div>
        <div class="sidebar-label">WORKSPACE</div>
        <div class="sidebar-active">◉ &nbsp; Patient Prediction</div>
        """)

        if error:
            st.html('<div class="sidebar-status status-error"><span class="status-dot"></span>Model Unavailable</div>')
        else:
            st.html('<div class="sidebar-status status-ready"><span class="status-dot"></span>Model Ready</div>')

        st.html("""
        <div class="sidebar-info">
            <div class="sidebar-info-title">ABOUT THE SYSTEM</div>
            Machine-learning based cardiovascular disease prediction using patient health indicators.
        </div>
        """)
        st.caption("CARDIO-AI • Prediction Workspace")
