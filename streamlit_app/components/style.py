"""CARDIO-AI shared styling and small UI pieces."""

import streamlit as st

# Colors used by the charts
PRIMARY = "#C2334D"
INK = "#1B2430"
MUTED = "#667085"
LINE = "#D0D5DD"

CSS = """
<style>

/* ---------- Page layout ---------- */

.block-container {
    padding-top: 3.5rem;
    padding-bottom: 4rem;
    max-width: 1180px;
}

h1, h2, h3 { letter-spacing: -0.02em; }

.block-container h2 { margin: 0; padding: 0.5rem 0 0.15rem; font-size: 1.7rem; }
.block-container h3 { margin: 0; padding: 0.25rem 0 0.7rem; }
.block-container hr { margin: 1.4rem 0; border-color: #E6E9F0; }

[data-testid="stCaptionContainer"] { margin-top: 0.1rem; color: #667085; opacity: 1; }
[data-testid="stCaptionContainer"] p { color: #667085; font-size: 0.85rem; }

[data-testid="stSidebar"] { background: #FFFFFF; border-right: 1px solid #E6E9F0; }

/* ---------- Hero ---------- */

.hero {
    background: linear-gradient(135deg, #1B2430 0%, #3A2A45 55%, #C2334D 140%);
    color: #FFFFFF;
    border-radius: 20px;
    padding: 34px 38px;
    margin-bottom: 20px;
    box-shadow: 0 8px 24px rgba(27, 36, 48, 0.10);
}
.hero h1 { color: #FFFFFF; margin: 0 0 8px 0; font-size: 2.35rem; font-weight: 800; }
.hero p { color: #E8E3EE; margin: 0; font-size: 1rem; max-width: 760px; line-height: 1.6; }

/* ---------- Disclaimer ---------- */

.disclaimer {
    background: #FFF8E6;
    border: 1px solid #F3DFA2;
    border-left: 4px solid #D98E04;
    color: #6B4E00;
    border-radius: 12px;
    padding: 14px 18px;
    font-size: 0.86rem;
    line-height: 1.65;
    margin: 0 0 1.2rem 0;
}

/* ---------- Sidebar ---------- */

[data-testid="stSidebarHeader"] { padding-bottom: 0; min-height: 2.5rem; }
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] { gap: 0.9rem; }
[data-testid="stSidebar"] hr { margin: 0.2rem 0; }

.sidebar-brand { text-align: center; padding: 4px 8px 10px; }
.sidebar-logo { font-size: 2.5rem; margin-bottom: 8px; }
.sidebar-name { font-size: 1.35rem; font-weight: 800; color: #1B2430; letter-spacing: -0.04em; }
.sidebar-caption { color: #667085; font-size: 0.76rem; margin-top: 4px; }
.sidebar-label { color: #667085; font-size: 0.7rem; font-weight: 800; letter-spacing: 0.1em; margin: 0 2px 8px; }

.sidebar-active {
    background: #FBECEF; border: 1px solid #F2D5DC; color: #A92F49;
    border-radius: 10px; padding: 11px 13px; font-size: 0.88rem; font-weight: 700;
}
.sidebar-status {
    border-radius: 10px; padding: 11px 13px; display: flex; align-items: center;
    gap: 9px; font-size: 0.85rem; font-weight: 700;
}
.status-ready { background: #E8F6EF; color: #15915F; }
.status-error { background: #FBE5E9; color: #C2334D; }
.status-dot { width: 8px; height: 8px; border-radius: 50%; background: currentColor; display: inline-block; }

.sidebar-info {
    background: #F7F7FA; border: 1px solid #E8E8EE; border-radius: 12px;
    padding: 13px; color: #667085; font-size: 0.8rem; line-height: 1.55;
}
.sidebar-info-title { color: #1B2430; font-weight: 750; font-size: 0.72rem; margin-bottom: 7px; letter-spacing: 0.04em; }

/* ---------- Tabs ---------- */

[data-baseweb="tab-list"] { gap: 6px; border-bottom: 1px solid #E6E9F0; }
[data-baseweb="tab"] { padding: 0.55rem 1rem; font-weight: 600; }
[data-baseweb="tab-panel"] { padding-top: 1.4rem; }

/* ---------- Form ---------- */

[data-testid="stForm"] {
    background: #FFFFFF; border: 1px solid #E6E9F0; border-radius: 18px;
    padding: 28px 30px 30px; box-shadow: 0 2px 8px rgba(16, 24, 40, 0.035);
}
[data-testid="stForm"] [data-testid="stVerticalBlock"] { gap: 0.9rem; }
[data-testid="stForm"] h3 { color: #1B2430; font-weight: 750; font-size: 1.2rem; padding: 0; }
[data-testid="stForm"] label p { font-size: 0.86rem; font-weight: 600; color: #344054; }
[data-testid="stForm"] hr { margin: 1.1rem 0; border-color: #E6E9F0; }

[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"] div[data-baseweb="select"] > div { border-radius: 9px; }

[data-testid="stFormSubmitButton"] button {
    background: #C2334D; color: #FFFFFF; border: none; border-radius: 11px;
    min-height: 48px; font-weight: 700; transition: 0.2s ease;
}
[data-testid="stFormSubmitButton"] button:hover { background: #A92F49; color: #FFFFFF; border: none; }

/* ---------- Cards ---------- */

.card {
    background: #FFFFFF; border: 1px solid #E7E7EB; border-radius: 20px;
    padding: 26px 28px; box-shadow: 0 4px 15px rgba(0, 0, 0, 0.035);
}
.card-title { font-size: 1.15rem; font-weight: 800; color: #292934; margin-bottom: 18px; }
.muted { color: #888; font-size: 0.8rem; }

.result {
    border-radius: 20px; padding: 30px 32px; margin: 4px 0 8px; border: 1px solid;
}
.result-pos { background: #FFF0F2; border-color: #F2C6D0; color: #B83250; }
.result-neg { background: #E9F8F0; border-color: #C5E8D5; color: #21845B; }
.result-top { display: flex; align-items: center; gap: 10px; font-size: 0.8rem; font-weight: 800; letter-spacing: 0.1em; margin-bottom: 16px; }
.result-top span { font-size: 1.3rem; }
.result-title { font-size: clamp(1.4rem, 3vw, 1.9rem); font-weight: 800; line-height: 1.3; margin-bottom: 10px; }
.result-text { color: #555; font-size: 0.95rem; line-height: 1.7; }

.grid-2 { display: grid; grid-template-columns: 1fr 1.5fr; gap: 1rem; align-items: stretch; }
.donut-wrap { text-align: center; }
.donut {
    width: 190px; height: 190px; border-radius: 50%; margin: 0 auto 20px;
    display: flex; align-items: center; justify-content: center;
}
.donut-inner {
    width: 148px; height: 148px; border-radius: 50%; background: #FFFFFF;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
}
.donut-number { font-size: 2.1rem; font-weight: 800; color: #292934; }
.donut-label { color: #888; font-size: 0.75rem; margin-top: 4px; }

.detail-name { color: #888; font-size: 0.8rem; margin-bottom: 6px; }
.detail-value { font-size: 1.3rem; font-weight: 750; line-height: 1.4; }
.detail-big { font-size: 1.8rem; font-weight: 800; color: #292934; }
.detail-line { height: 1px; background: #EEEEEE; margin: 18px 0; }
.note { background: #F7F7F9; border-radius: 10px; padding: 12px 14px; color: #777; font-size: 0.78rem; line-height: 1.7; margin-top: 16px; }

.bar-row { display: grid; grid-template-columns: 230px 1fr 64px; gap: 14px; align-items: center; margin-bottom: 14px; }
.bar-name { font-size: 0.9rem; color: #344054; font-weight: 600; }
.bar-track { height: 14px; border-radius: 20px; background: #F0E8EB; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 20px; }
.bar-value { font-size: 0.9rem; font-weight: 750; color: #292934; text-align: right; }

.kv-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.kv {
    background: #FFFFFF; border: 1px solid #E7E7EB; border-radius: 16px;
    padding: 18px 16px; box-shadow: 0 3px 12px rgba(0, 0, 0, 0.025);
}
.kv-name { color: #888; font-size: 0.8rem; margin-bottom: 10px; }
.kv-value { color: #292934; font-size: 1.3rem; font-weight: 750; overflow-wrap: anywhere; }

div[data-testid="stMetric"] {
    background: #FFFFFF; border: 1px solid #E6E9F0; border-radius: 14px; padding: 14px 16px;
}

.step-list { margin: 0; padding-left: 1.2rem; color: #344054; line-height: 1.9; font-size: 0.95rem; }

/* ---------- Small screens ---------- */

@media (max-width: 900px) {
    .grid-2 { grid-template-columns: 1fr; }
    .kv-grid { grid-template-columns: repeat(2, 1fr); }
    .bar-row { grid-template-columns: 1fr 64px; }
    .bar-track { grid-column: 1 / -1; order: 3; }
}
@media (max-width: 768px) {
    .block-container { padding-left: 1rem; padding-right: 1rem; }
    .hero { padding: 25px 22px; }
    .hero h1 { font-size: 1.8rem; }
    [data-testid="stForm"] { padding: 16px; }
}

</style>
"""


def inject_css():
    st.markdown(CSS, unsafe_allow_html=True)


def hero(title, subtitle):
    st.html(
        f'<div class="hero"><h1>🫀 {title}</h1><p>{subtitle}</p></div>'
    )


def disclaimer(text):
    st.html(f'<div class="disclaimer">⚠️ {text}</div>')
