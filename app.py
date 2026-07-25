import streamlit as st
import re
import os
import pandas as pd
import numpy as np
from datetime import datetime
from urllib.parse import urlparse
from PIL import Image

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="CyberSafe AI - Security Suite",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# CSS
# ==========================================================

st.markdown("""
<style>

/* Main center area - full black background */
.stApp{
    background:#0B0B0B !important;
}

.block-container{
    padding-top:1rem;
    padding-bottom:1rem;
    background:#0B0B0B !important;
}

header{
    visibility:hidden;
}

#MainMenu{
    visibility:hidden;
}

footer{
    visibility:hidden;
}

/* Sidebar stays light */
section[data-testid="stSidebar"]{
    background:#F8FAFC;
}

/* Main area text - white (sidebar excluded, it keeps its own dark text) */
.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5,
.stApp p, .stApp span, .stApp label, .stApp div{
    color:#FFFFFF;
}

/* Sidebar text stays dark for readability on the light sidebar */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] div{
    color:#0F172A !important;
}

/* Metric styling for dark background */
div[data-testid="stMetricValue"]{
    color:#38BDF8 !important;
    font-weight:800 !important;
}
div[data-testid="stMetricLabel"]{
    color:#9CA3AF !important;
}

/* Textbox */

.stTextInput input{
    color:black !important;
    background:#ffffff !important;
}

.stTextArea textarea{
    color:black !important;
    background:#ffffff !important;
}

/* Button */

.stButton>button{
    width:100%;
    border-radius:12px;
    height:48px;
    background:#2563EB;
    color:white;
    border:none;
    font-weight:bold;
}

/* Center header logo row */
.brand-header-row{
    display:flex;
    align-items:center;
    gap:18px;
    margin-bottom:6px;
}

</style>
""",unsafe_allow_html=True)

# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def limit_score(score):
    return min(max(score,0),100)

def safety_score(risk):
    return 100-risk

def risk_label(risk):

    if risk>=70:
        return "CRITICAL"

    elif risk>=40:
        return "SUSPICIOUS"

    else:
        return "SAFE"

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    logo="assets/logo.png"

    if os.path.exists(logo):

        st.image(logo,width=180)

    else:

        st.markdown(
        """
        <div style="text-align:center;">

        <div style="font-size:120px;">
        🛡️
        </div>

        <h2 style="margin-top:-10px;">
        CyberSafe AI
        </h2>

        <p style="color:gray;">
        Enterprise Security Suite
        </p>

        </div>
        """,
        unsafe_allow_html=True)

    st.divider()

    page=st.radio(

        "Navigation",

        [

            "🏠 Dashboard",

            "📧 Email Scanner",

            "🌐 URL Scanner",

            "🔐 Password Security"

        ]

    )

    st.divider()

    st.success("🟢 Engine : Operational")

    st.success("🟢 Database : Updated")

    st.success("🟢 AI Model : Active")

    st.caption(datetime.now().strftime("%d %B %Y"))

# ==========================================================
# DASHBOARD
# ==========================================================

if page=="🏠 Dashboard":

    logo="assets/logo.png"

    if os.path.exists(logo):

        col_logo,col_title=st.columns([1,10])

        with col_logo:
            st.image(logo,width=48)

        with col_title:
            st.markdown("# Cyber Defense Command Center")

    else:

        st.markdown("# 🛡️ Cyber Defense Command Center")

    st.caption("Real-time Cyber Threat Monitoring Platform")

    c1,c2,c3=st.columns(3)

    with c1:

        st.metric(

            "Active Node Perimeter",

            "Secured",

            "98.8% Uptime"

        )

    with c2:

        st.metric(

            "Scanned Vector Volume",

            "14,820 /hr",

            "+12% Load"

        )

    with c3:

        st.metric(

            "Mitigated Anomalies",

            "342 Alerts",

            "-8% Critical",

            delta_color="inverse"

        )

    st.divider()

    st.markdown("### 📈 Live Infrastructure Threat Stream")

    # NOTE: Abhi ye sample/dummy data hai (structure real API ke liye ready hai).
    # Baad mein API mil jaye to yahan real data se replace kar dena.
    rng = np.random.default_rng(seed=int(datetime.now().strftime("%H")))
    chart_data = pd.DataFrame(
        {
            "Email Payloads": np.clip(rng.normal(45, 12, 20), 5, None),
            "Network URLs": np.clip(rng.normal(20, 10, 20), 1, None),
            "Credential Brute-Force": np.clip(rng.normal(15, 7, 20), 1, None),
        }
    )

    st.markdown(
        '<div style="background:#FFFFFF;border-radius:10px;padding:16px 16px 4px 16px;">',
        unsafe_allow_html=True,
    )
    st.area_chart(chart_data, height=380, color=["#93C5FD", "#EF4444", "#3B82F6"])
    st.markdown('</div>', unsafe_allow_html=True)

    st.divider()

    st.info("Dashboard Ready")

# ===========================
# PART 1 END
# ===========================
# ==========================================================
# EMAIL SCANNER
# ==========================================================

elif page=="📧 Email Scanner":

    st.title("📧 AI Email Threat Scanner")
    st.caption("Analyze suspicious emails for phishing indicators.")

    email_text=st.text_area(
        "Paste Email Content",
        height=220,
        placeholder="Paste suspicious email here..."
    )

    if st.button("🔍 Analyze Email"):

        if email_text.strip()=="":

            st.warning("Please paste an email first.")

        else:

            score=0
            findings=[]

            keywords={
                "urgent":15,
                "verify":15,
                "password":20,
                "login":15,
                "bank":15,
                "otp":15,
                "click here":20,
                "account suspended":20,
                "winner":20,
                "claim":15
            }

            text=email_text.lower()

            for word,value in keywords.items():

                if word in text:

                    score+=value
                    findings.append(f"⚠ {word}")

            if re.search(r"http://",text):

                score+=20
                findings.append("⚠ Insecure HTTP Link")

            if re.search(r"https?://",text):

                findings.append("🔗 URL Detected")

            if "bit.ly" in text or "tinyurl" in text:

                score+=20
                findings.append("⚠ URL Shortener")

            score=limit_score(score)

            if score>=70:

                st.error(f"🚨 High Risk ({score}%)")

            elif score>=40:

                st.warning(f"⚠ Medium Risk ({score}%)")

            else:

                st.success(f"✅ Safe ({score}%)")

            st.progress(score/100)

            st.subheader("Threat Indicators")

            if findings:

                for item in findings:

                    st.write(item)

            else:

                st.success("No phishing indicators detected.")

# ==========================================================
# URL SCANNER
# ==========================================================

elif page=="🌐 URL Scanner":

    st.title("🌐 AI URL Threat Scanner")

    st.caption("Analyze suspicious URLs.")

    url=st.text_input(

        "Enter URL",

        placeholder="https://example.com"

    )

    if st.button("🚀 Scan URL"):

        if url=="":

            st.warning("Please enter a URL.")

        else:

            risk=0

            reasons=[]

            parsed=urlparse(url)

            domain=parsed.netloc

            if not url.startswith("https://"):

                risk+=30
                reasons.append("HTTP detected")

            suspicious=[
                ".xyz",
                ".top",
                ".click",
                ".gq",
                ".tk",
                ".buzz"
            ]

            for item in suspicious:

                if domain.endswith(item):

                    risk+=20
                    reasons.append(f"Suspicious TLD ({item})")

            if re.search(r"\d+\.\d+\.\d+\.\d+",domain):

                risk+=30
                reasons.append("IP Address Used")

            if "@" in url:

                risk+=20
                reasons.append("@ Symbol Found")

            if len(url)>80:

                risk+=10
                reasons.append("Very Long URL")

            risk=limit_score(risk)

            if risk>=70:

                st.error(f"🚨 Dangerous URL ({risk}%)")

            elif risk>=40:

                st.warning(f"⚠ Suspicious URL ({risk}%)")

            else:

                st.success(f"✅ Safe URL ({risk}%)")

            st.progress(risk/100)

            st.subheader("Detection Report")

            if reasons:

                for r in reasons:

                    st.write("•",r)

            else:

                st.success("No suspicious indicators detected.")
                # ==========================================================
# PASSWORD SECURITY HUB
# ==========================================================

elif page=="🔐 Password Security":

    st.title("🔐 Password Security Hub")

    st.caption("Evaluate password strength using AI-based security checks.")

    password=st.text_input(

        "Enter Password",

        type="password",

        placeholder="Type your password"

    )

    if password!="":

        score=0

        checks=[]

        if len(password)>=8:
            score+=20
            checks.append("✅ Minimum Length")

        else:
            checks.append("❌ Password should be at least 8 characters")

        if re.search(r"[A-Z]",password):
            score+=20
            checks.append("✅ Uppercase Letter")

        else:
            checks.append("❌ Missing Uppercase Letter")

        if re.search(r"[a-z]",password):
            score+=20
            checks.append("✅ Lowercase Letter")

        else:
            checks.append("❌ Missing Lowercase Letter")

        if re.search(r"[0-9]",password):
            score+=20
            checks.append("✅ Number")

        else:
            checks.append("❌ Missing Number")

        if re.search(r"[!@#$%^&*()_+=<>?/{}~]",password):
            score+=20
            checks.append("✅ Special Character")

        else:
            checks.append("❌ Missing Special Character")

        st.progress(score/100)

        c1,c2,c3=st.columns(3)

        with c1:
            st.metric("Strength",f"{score}%")

        with c2:
            st.metric("Length",len(password))

        with c3:

            if score>=80:
                st.metric("Status","Strong 🟢")

            elif score>=50:
                st.metric("Status","Medium 🟡")

            else:
                st.metric("Status","Weak 🔴")

        st.subheader("Security Report")

        for item in checks:
            st.write(item)

        st.divider()

        if score>=80:

            st.success("Excellent! Your password follows recommended security practices.")

        elif score>=50:

            st.warning("Your password is acceptable, but adding more complexity would improve security.")

        else:

            st.error("Weak password detected. Improve it before using it for important accounts.")

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.markdown(
"""
<div style="text-align:center;padding:15px;">

<h3 style="color:#2563EB;">
🛡️ CyberSafe AI
</h3>

<p style="color:gray;">
AI Powered Cyber Security Platform
</p>

<p style="font-size:13px;color:#888888;">
Designed for Email Security • URL Intelligence • Password Protection
</p>

</div>
""",
unsafe_allow_html=True
)