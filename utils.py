import streamlit as st
import plotly.graph_objects as go
from datetime import datetime

# ==========================================================
# APP INFO
# ==========================================================

APP_NAME = "CyberSafe AI"
VERSION = "1.0"

PRIMARY = "#2563EB"
SUCCESS = "#16A34A"
WARNING = "#F59E0B"
DANGER = "#DC2626"
BACKGROUND = "#F8FAFC"
CARD = "#FFFFFF"
TEXT = "#1E293B"

# ==========================================================
# COMMON FUNCTIONS
# ==========================================================

def limit_score(score):
    return max(0, min(100, score))


def safety_score(risk):
    return 100 - limit_score(risk)


def risk_label(score):
    score = limit_score(score)

    if score >= 80:
        return "Critical"

    elif score >= 60:
        return "High"

    elif score >= 30:
        return "Medium"

    return "Low"


def scan_time():
    return datetime.now().strftime("%d %b %Y  %I:%M %p")


# ==========================================================
# GLOBAL CSS
# ==========================================================

def apply_custom_css():

    st.markdown(
        f"""
<style>

.stApp {{
    background:{BACKGROUND};
}}

.block-container {{
    padding-top:2rem;
}}

section[data-testid="stSidebar"] {{
    background:white;
    border-right:2px solid #E5E7EB;
}}

h1,h2,h3,h4,h5,h6,p,label,span {{
    color:{TEXT};
}}

div[data-testid="metric-container"] {{
    background:white;
    border-radius:15px;
    padding:18px;
    border:1px solid #E5E7EB;
    box-shadow:0 4px 15px rgba(0,0,0,.08);
}}

.stButton>button {{

    background:{PRIMARY};
    color:white;
    border:none;
    border-radius:10px;
    height:48px;
    width:100%;
    font-weight:bold;
}}

.stButton>button:hover {{

    background:#1D4ED8;
    color:white;
}}

.stTextInput input,
.stTextArea textarea {{

    border-radius:10px;
}}

</style>
""",
        unsafe_allow_html=True,
    )


# ==========================================================
# HEADER
# ==========================================================

def render_header(title, subtitle):

    st.markdown(
        f"""
<h1 style="color:{PRIMARY};margin-bottom:0px;">
🛡️ {title}
</h1>

<p style="font-size:17px;color:#475569;">
{subtitle}
</p>

<hr>
""",
        unsafe_allow_html=True,
    )


# ==========================================================
# FOOTER
# ==========================================================

def render_footer():

    st.markdown("---")

    st.caption(
        f"{APP_NAME} | Version {VERSION} | © {datetime.now().year}"
    )


# ==========================================================
# GAUGE
# ==========================================================

def render_gauge(score):

    score = limit_score(score)

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": PRIMARY},
                "steps": [
                    {"range": [0, 40], "color": "#FECACA"},
                    {"range": [40, 70], "color": "#FDE68A"},
                    {"range": [70, 100], "color": "#BBF7D0"},
                ],
            },
        )
    )

    fig.update_layout(
        height=250,
        margin=dict(l=20, r=20, t=30, b=20),
        paper_bgcolor="white",
        font=dict(color=TEXT),
    )

    return fig