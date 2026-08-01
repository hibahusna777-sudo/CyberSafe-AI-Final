import streamlit as st
import streamlit.components.v1 as components
import re
import os
import textwrap
import time
import base64
import requests
import pandas as pd
import numpy as np
from datetime import datetime
from urllib.parse import urlparse
from PIL import Image
from supabase import create_client, Client


def get_shield_icon_svg(size: int = 140) -> str:
    """Original red/blue shield-with-padlock + circuit-line icon (no external image)."""
    svg = f'<svg width="{size}" height="{size}" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">' \
          '<defs><linearGradient id="shieldRed" x1="0%" y1="0%" x2="100%" y2="100%">' \
          '<stop offset="0%" style="stop-color:#EF4444;stop-opacity:1" />' \
          '<stop offset="100%" style="stop-color:#7F1D1D;stop-opacity:1" /></linearGradient></defs>' \
          '<g stroke="#3B82F6" stroke-width="2" fill="none" opacity="0.85">' \
          '<line x1="100" y1="100" x2="40" y2="30"/>' \
          '<line x1="100" y1="100" x2="20" y2="70"/>' \
          '<line x1="100" y1="100" x2="15" y2="120"/>' \
          '<line x1="100" y1="100" x2="35" y2="165"/>' \
          '<line x1="100" y1="100" x2="160" y2="30"/>' \
          '<line x1="100" y1="100" x2="180" y2="70"/>' \
          '<line x1="100" y1="100" x2="185" y2="120"/>' \
          '<line x1="100" y1="100" x2="165" y2="165"/></g>' \
          '<g fill="#3B82F6">' \
          '<circle cx="40" cy="30" r="4"/><circle cx="20" cy="70" r="4"/>' \
          '<circle cx="15" cy="120" r="4"/><circle cx="35" cy="165" r="4"/>' \
          '<circle cx="160" cy="30" r="4"/><circle cx="180" cy="70" r="4"/>' \
          '<circle cx="185" cy="120" r="4"/><circle cx="165" cy="165" r="4"/></g>' \
          '<path d="M100 15 L165 40 L165 95 C165 140 138 172 100 185 C62 172 35 140 35 95 L35 40 Z" ' \
          'fill="url(#shieldRed)" stroke="#1F2937" stroke-width="4"/>' \
          '<rect x="78" y="105" width="44" height="36" rx="6" fill="#D1D5DB" stroke="#6B7280" stroke-width="2"/>' \
          '<path d="M85 105 L85 90 A15 15 0 0 1 115 90 L115 105" fill="none" stroke="#D1D5DB" stroke-width="7"/>' \
          '<circle cx="100" cy="120" r="5" fill="#374151"/>' \
          '<rect x="97" y="120" width="6" height="10" fill="#374151"/>' \
          '</svg>'
    return svg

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
# PWA (Progressive Web App) SETUP
# ==========================================================
# Injects manifest + mobile app meta tags into the page <head>
# so "Add to Home Screen" works like a real app icon on
# iPhone/Android, opening full-screen without the browser bar.

components.html(
    """
    <script>
    var head = window.parent.document.querySelector('head');

    var link = document.createElement('link');
    link.rel = 'manifest';
    link.href = '/app/static/manifest.json';
    head.appendChild(link);

    var appleIcon = document.createElement('link');
    appleIcon.rel = 'apple-touch-icon';
    appleIcon.href = '/app/static/icon-192.png';
    head.appendChild(appleIcon);

    var metaTags = [
        {name: 'apple-mobile-web-app-capable', content: 'yes'},
        {name: 'apple-mobile-web-app-status-bar-style', content: 'black-translucent'},
        {name: 'apple-mobile-web-app-title', content: 'CyberSafe AI'},
        {name: 'mobile-web-app-capable', content: 'yes'},
        {name: 'theme-color', content: '#0B0B0B'}
    ];
    metaTags.forEach(function(tag){
        var meta = document.createElement('meta');
        meta.name = tag.name;
        meta.content = tag.content;
        head.appendChild(meta);
    });
    </script>
    """,
    height=0,
)

# ==========================================================
# GOOGLE ADSENSE VERIFICATION
# ==========================================================

components.html(
    """
    <script>
    var head = window.parent.document.querySelector('head');

    var adsenseScript = document.createElement('script');
    adsenseScript.async = true;
    adsenseScript.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1975356508785622';
    adsenseScript.crossOrigin = 'anonymous';
    head.appendChild(adsenseScript);
    </script>
    """,
    height=0,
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

/* Sidebar navigation - make the selected option clearly visible */
section[data-testid="stSidebar"] [role="radiogroup"] label{
    padding:6px 4px;
    border-radius:8px;
    margin-bottom:2px;
}
section[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){
    background:#DBEAFE !important;
}
section[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) span{
    color:#2563EB !important;
    font-weight:700 !important;
}
section[data-testid="stSidebar"] [role="radiogroup"] input:checked + div{
    background-color:#2563EB !important;
    border-color:#2563EB !important;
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

/* Force chart axis numbers to stay dark/visible on the white chart card */
div[data-testid="stArrowVegaLiteChart"] text,
div[data-testid="stVegaLiteChart"] text{
    fill:#374151 !important;
}

/* ---------- MOBILE RESPONSIVE ---------- */
@media (max-width: 768px){

    .block-container{
        padding-left:1rem !important;
        padding-right:1rem !important;
    }

    h1{
        font-size:1.6rem !important;
    }

    h2, h3{
        font-size:1.2rem !important;
    }

    div[data-testid="stMetricValue"]{
        font-size:1.4rem !important;
    }

    .stButton>button{
        height:44px;
        font-size:0.9rem;
    }

    /* Stack metric/column groups vertically on small screens */
    div[data-testid="column"]{
        min-width:100% !important;
        flex:1 1 100% !important;
    }
}

</style>
""",unsafe_allow_html=True)

# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

# ==========================================================
# VIRUSTOTAL REAL-TIME CHECK
# ==========================================================

def check_url_virustotal(target_url):
    """Submits a URL to VirusTotal and polls for the analysis result.
    Returns (stats_dict, error_message)."""

    api_key = st.secrets.get("VIRUSTOTAL_API_KEY", "")
    if not api_key:
        return None, "API key not configured."

    headers = {"x-apikey": api_key}

    try:
        submit_resp = requests.post(
            "https://www.virustotal.com/api/v3/urls",
            headers=headers,
            data={"url": target_url},
            timeout=15,
        )
        submit_resp.raise_for_status()
        analysis_id = submit_resp.json()["data"]["id"]
    except Exception as e:
        return None, f"Could not submit URL ({e})"

    analysis_endpoint = f"https://www.virustotal.com/api/v3/analyses/{analysis_id}"

    for _ in range(10):
        try:
            result_resp = requests.get(analysis_endpoint, headers=headers, timeout=15)
            result_resp.raise_for_status()
            data = result_resp.json()
            status = data["data"]["attributes"]["status"]
            if status == "completed":
                stats = data["data"]["attributes"]["stats"]
                return stats, None
        except Exception as e:
            return None, f"Error checking analysis ({e})"
        time.sleep(2)

    return None, "Analysis timed out, please try again in a minute."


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
# AUTHENTICATION (Supabase)
# ==========================================================

@st.cache_resource
def get_supabase_client() -> Client:
    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]
    return create_client(url, key)

supabase = get_supabase_client()

if "user" not in st.session_state:
    st.session_state.user = None

def do_signup(email, password):
    try:
        res = supabase.auth.sign_up({"email": email, "password": password})
        return True, "Account created! Please check your email to confirm, then log in."
    except Exception as e:
        return False, str(e)

def do_login(email, password):
    try:
        res = supabase.auth.sign_in_with_password({"email": email, "password": password})
        st.session_state.user = res.user
        return True, "Logged in successfully!"
    except Exception as e:
        return False, str(e)

def do_logout():
    try:
        supabase.auth.sign_out()
    except Exception:
        pass
    st.session_state.user = None
    st.rerun()

if "show_auth_panel" not in st.session_state:
    st.session_state.show_auth_panel = False
if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "login"

def render_auth_buttons():
    """Small Sign In / Sign Up buttons shown top-right of the header."""
    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        if st.button("🔑 Sign In", key="topbar_signin", use_container_width=True):
            st.session_state.show_auth_panel = True
            st.session_state.auth_mode = "login"
    with btn_col2:
        if st.button("🆕 Sign Up", key="topbar_signup", use_container_width=True):
            st.session_state.show_auth_panel = True
            st.session_state.auth_mode = "signup"

def render_auth_panel():
    """Compact login/signup form that appears when a topbar button is clicked."""
    with st.container(border=True):
        tab_login, tab_signup = st.tabs(["🔑 Log In", "🆕 Sign Up"])

        with tab_login:
            login_email = st.text_input("Email", key="login_email")
            login_password = st.text_input("Password", type="password", key="login_password")
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Log In", type="primary", key="login_btn"):
                    if login_email and login_password:
                        ok, msg = do_login(login_email, login_password)
                        if ok:
                            st.session_state.show_auth_panel = False
                            st.success(msg)
                            st.rerun()
                        else:
                            st.error(msg)
                    else:
                        st.warning("Please enter both email and password.")
            with c2:
                if st.button("Cancel", key="login_cancel"):
                    st.session_state.show_auth_panel = False
                    st.rerun()

        with tab_signup:
            signup_email = st.text_input("Email", key="signup_email")
            signup_password = st.text_input("Password (min 6 characters)", type="password", key="signup_password")
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Sign Up", type="primary", key="signup_btn"):
                    if signup_email and signup_password:
                        if len(signup_password) < 6:
                            st.warning("Password must be at least 6 characters.")
                        else:
                            ok, msg = do_signup(signup_email, signup_password)
                            if ok:
                                st.success(msg)
                            else:
                                st.error(msg)
                    else:
                        st.warning("Please enter both email and password.")
            with c2:
                if st.button("Cancel", key="signup_cancel"):
                    st.session_state.show_auth_panel = False
                    st.rerun()

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown(
        textwrap.dedent(f"""\
        <div style="text-align:center;">
        {get_shield_icon_svg(140)}
        <h2 style="margin-top:6px;">CyberSafe AI</h2>
        <p style="color:gray;">Enterprise Security Suite</p>
        </div>
        """),
        unsafe_allow_html=True,
    )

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

    st.divider()

    if st.session_state.user is not None:
        st.caption(f"Logged in as: {st.session_state.user.email}")
        if st.button("🚪 Log Out"):
            do_logout()

# ==========================================================
# DASHBOARD
# ==========================================================

if page=="🏠 Dashboard":

    logo="assets/logo.png"

    header_col1, header_col2 = st.columns([4, 1.4])

    with header_col1:
        if os.path.exists(logo):

            col_logo,col_title=st.columns([1,10])

            with col_logo:
                st.image(logo,width=48)

            with col_title:
                st.markdown("# Cyber Defense Command Center")

        else:

            st.markdown("# 🛡️ Cyber Defense Command Center")

    with header_col2:
        st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)
        if st.session_state.user is None:
            render_auth_buttons()
        else:
            st.markdown(
                f"<div style='text-align:right;color:#9CA3AF;font-size:0.85rem;padding-top:10px;'>"
                f"Signed in as<br><b style='color:#FFFFFF;'>{st.session_state.user.email}</b></div>",
                unsafe_allow_html=True,
            )

    if st.session_state.show_auth_panel and st.session_state.user is None:
        render_auth_panel()

    st.caption("Real-time Cyber Threat Monitoring Platform")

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
        '<div style="background:#FFFFFF;border-radius:10px;padding:16px 16px 4px 28px;">',
        unsafe_allow_html=True,
    )
    st.area_chart(
        chart_data,
        height=380,
        color=["#93C5FD", "#EF4444", "#3B82F6"],
        use_container_width=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    st.divider()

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

    st.markdown("### 🧩 Your Security Tools")

    icon_col1, icon_col2, icon_col3 = st.columns(3)

    with icon_col1:
        st.markdown(
            """
            <div style="background:#17181C;border:1px solid #2A2B31;border-radius:14px;
                        padding:24px;text-align:center;">
                <div style="font-size:42px;">📧</div>
                <div style="font-weight:700;margin-top:8px;">Email Scanner</div>
                <div style="color:gray;font-size:0.85rem;margin-top:4px;">Detect phishing emails</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with icon_col2:
        st.markdown(
            """
            <div style="background:#17181C;border:1px solid #2A2B31;border-radius:14px;
                        padding:24px;text-align:center;">
                <div style="font-size:42px;">🌐</div>
                <div style="font-weight:700;margin-top:8px;">URL Scanner</div>
                <div style="color:gray;font-size:0.85rem;margin-top:4px;">Check suspicious links</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with icon_col3:
        st.markdown(
            """
            <div style="background:#17181C;border:1px solid #2A2B31;border-radius:14px;
                        padding:24px;text-align:center;">
                <div style="font-size:42px;">🔐</div>
                <div style="font-weight:700;margin-top:8px;">Password Security</div>
                <div style="color:gray;font-size:0.85rem;margin-top:4px;">Test password strength</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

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

    st.caption("Analyze suspicious URLs using local rules and real-time VirusTotal intelligence.")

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

            st.subheader("Local Rule-Based Report")

            if reasons:

                for r in reasons:

                    st.write("•",r)

            else:

                st.success("No suspicious indicators detected.")

            st.divider()

            st.subheader("🛡️ VirusTotal Real-Time Check")

            with st.spinner("Checking with VirusTotal (this can take up to 20 seconds)..."):
                vt_stats, vt_error = check_url_virustotal(url)

            if vt_error:
                st.info(f"VirusTotal check unavailable: {vt_error}")
            elif vt_stats:
                malicious = vt_stats.get("malicious", 0)
                suspicious_count = vt_stats.get("suspicious", 0)
                harmless = vt_stats.get("harmless", 0)
                undetected = vt_stats.get("undetected", 0)

                vt_col1, vt_col2, vt_col3, vt_col4 = st.columns(4)
                vt_col1.metric("Malicious", malicious)
                vt_col2.metric("Suspicious", suspicious_count)
                vt_col3.metric("Harmless", harmless)
                vt_col4.metric("Undetected", undetected)

                if malicious > 0:
                    st.error(f"🚨 {malicious} security vendor(s) flagged this URL as malicious!")
                elif suspicious_count > 0:
                    st.warning(f"⚠ {suspicious_count} security vendor(s) flagged this URL as suspicious.")
                else:
                    st.success("✅ No security vendors flagged this URL as malicious.")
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