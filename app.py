import streamlit as st
import re
from datetime import datetime
from urllib.parse import urlparse

# --- CORE TELEMETRY STUBS (Replacing imported utils for 0-error standalone execution) ---
def limit_score(score):
    return min(max(score, 0), 100)

def safety_score(risk):
    return 100 - risk

def risk_label(risk):
    if risk >= 65: return "CRITICAL"
    if risk >= 35: return "SUSPICIOUS"
    return "LOW RISK"

# --- CORE INTERFACE MODULES ---

def render_email_scanner():
    st.markdown("## 📧 Predictive Email Threat Scanner")
    st.caption("Heuristic network payload analysis targeting credential harvesting vectors and lexical markers.")
    
    st.subheader("📋 Payload Entry Surface")
    email_content = st.text_area(
        "Paste Input Email",
        height=200,
        placeholder="Drop raw header strings or corporate message body text here...",
        label_visibility="collapsed"
    )
    
    if st.button("🚀 Analyze Email Architecture", type="primary", use_container_width=True):
        if not email_content.strip():
            st.warning("⚠️ Execution Halted: Input evaluation surface cannot be null.")
            return
        
        reasons = []
        recommendations = []
        risk_points = 0
        
        # Heuristics Evaluation
        keywords = ["urgent", "verify", "password", "bank", "click", "free", "login", "otp", "limited time", "account"]
        matched_keywords = [kw for kw in keywords if re.search(r'\b' + re.escape(kw) + r'\b', email_content, re.IGNORECASE)]
        if matched_keywords:
            risk_points += len(matched_keywords) * 12
            reasons.append(f"Harvesting Risk Flags: Identified high-priority markers [{', '.join(matched_keywords)}]")
            recommendations.append("Isolate communication chain; mitigate interactions with time-sensitive commercial indicators.")
            
        if re.findall(r'http://[^\s]+', email_content):
            risk_points += 25
            reasons.append("Transport Protocol Deficit: Plaintext HTTP node sequence discovered.")
            recommendations.append("Enforce operational perimeter block on unencrypted URL transfers.")
            
        shorteners = ["bit.ly", "tinyurl.com", "t.co", "goo.gl"]
        found_shorteners = [s for s in shorteners if s in email_content.lower()]
        if found_shorteners:
            risk_points += 20
            reasons.append(f"Proxy Link Architecture: Obfuscated routing strings matched ({', '.join(found_shorteners)})")
            recommendations.append("Utilize sandbox expansion nodes before decoding destination headers.")
            
        if ".onion" in email_content.lower():
            risk_points += 40
            reasons.append("Darknet Routing Target: Explicit .onion hidden service mapping inside payload.")
            recommendations.append("Flag deployment; unexpected cross-network tunneling markers matched.")

        calc_risk = limit_score(risk_points)
        calc_safety = safety_score(calc_risk)
        tier = risk_label(calc_risk)
        
        if calc_risk >= 50:
            st.error(f"🚨 Anomalous Signatures Flagged — Threat Tier: {tier}")
        else:
            st.info(f"🛡️ Operational Posture Clear — Threat Tier: {tier}")
            
        st.markdown("### 📊 Metrics Matrix")
        m_col1, m_col2, m_col3 = st.columns(3)
        m_col1.metric("Risk Score", f"{calc_risk}%", delta=f"{calc_risk}%", delta_color="inverse")
        m_col2.metric("Safety Index", f"{calc_safety}%")
        m_col3.metric("Assessment Status", tier)
        
        st.divider()
        t1, t2 = st.tabs(["🔍 Diagnostics Log", "🛠️ Actionable Remediation"])
        with t1:
            if not reasons: st.success("System pristine. No malicious heuristic signatures triggered.")
            for r in reasons: st.error(f"• {r}")
        with t2:
            if not recommendations: st.success("Maintain default organizational perimeter parameters.")
            for rec in recommendations: st.info(f"💡 {rec}")

def render_password_tools():
    st.markdown("## 🔐 Enterprise Password Cryptographic Hub")
    st.caption("Dynamic dynamic entropy checking and policy structure compliance mapping.")
    
    st.subheader("🔑 Cryptographic Testing Layer")
    password = st.text_input("Enter Assessment Target", type="password", placeholder="Type credential layout...", label_visibility="collapsed")
    
    if password:
        c_len = len(password) >= 10
        c_up = bool(re.search(r'[A-Z]', password))
        c_low = bool(re.search(r'[a-z]', password))
        c_num = bool(re.search(r'[0-9]', password))
        c_spec = bool(re.search(r'[^a-zA-Z0-9]', password))
        
        passed_scores = sum([c_len, c_up, c_low, c_num, c_spec])
        entropy_ratio = passed_scores * 20
        
        if passed_scores <= 2:
            st.error("🚨 CRITICAL METRIC ALERT: Weak Encryption Topology")
        elif passed_scores <= 4:
            st.warning("⚠️ CONDITIONAL COMPLIANCE: Medium String Complexity")
        else:
            st.success("🛡️ ENHANCED SECURITY POSTURE: Enterprise Grade Integrity")
            st.balloons()
            
        m_col1, m_col2 = st.columns(2)
        m_col1.metric("Entropy Rating", f"{entropy_ratio}%")
        m_col2.metric("Character Count", f"{len(password)} Units")
        
        st.progress(entropy_ratio / 100)
        st.divider()
        
        t1, t2 = st.tabs(["📊 Policy Verification Matrix", "📐 Optimization Mapping"])
        with t1:
            st.markdown(f"{'🔵' if c_len else '⚪'} Length Constraints Check (Target ≥ 10 Characters)")
            st.markdown(f"{'🔵' if c_up else '⚪'} Casing Architecture: Uppercase Node present")
            st.markdown(f"{'🔵' if c_low else '⚪'} Casing Architecture: Lowercase Node present")
            st.markdown(f"{'🔵' if c_num else '⚪'} Integer Density: Numeric presence verified")
            st.markdown(f"{'🔵' if c_spec else '⚪'} Complexity Density: Non-alphanumeric token verified")
        with t2:
            if passed_scores == 5:
                st.info("Credential structure matches strict cryptographic storage standards.")
            else:
                if not c_len: st.error("Deficit: Increase structural length past 10 characters to elevate attack-time parameters.")
                if not c_up or not c_low: st.warning("Deficit: Mix case nodes to break dictionary pattern mappings.")
                if not c_num or not c_spec: st.warning("Deficit: Interlace structural tokens with mathematical symbols.")
    else:
        st.info("Input a validation target payload above to generate live compliance metrics.")

def render_url_scanner():
    st.markdown("## 🌐 Next-Gen URL Vector & Registry Scanner")
    st.caption("Instant network host breakdown, DNS proxy detection, and directory threat parsing.")
    
    st.subheader("🔗 Address Mapping Surface")
    target_url = st.text_input("Target Pointer", placeholder="https://secure-gateway-update.xyz/login/...", label_visibility="collapsed")
    
    if target_url:
        url_clean = target_url.strip()
        if not url_clean.startswith(('http://', 'https://')):
            parsed = urlparse('http://' + url_clean)
        else:
            parsed = urlparse(url_clean)
            
        domain = parsed.netloc or parsed.path.split('/')[0]
        path = parsed.path
        
        reasons, recommendations = [], []
        threat_metrics = 0
        
        if not url_clean.startswith('https://'):
            threat_metrics += 35
            reasons.append("Insecure Socket Context: Node relies on cleartext metadata distribution.")
            recommendations.append("Reject active transit over endpoints failing to maintain TLS validation layers.")
            
        suspicious_tlds = ['.xyz', '.top', '.work', '.click', '.gq', '.tk', '.buzz']
        if any(domain.endswith(tld) for tld in suspicious_tlds):
            threat_metrics += 25
            reasons.append("Low-Reputation Global Registry: Host registered under highly volatile generic TLD.")
            recommendations.append("Cross-examine infrastructure identity against certified global corporate domains.")
            
        if bool(re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', domain)):
            threat_metrics += 40
            reasons.append("Direct Network Pointer (Bypassed DNS): Targeting raw IP structure directly.")
            recommendations.append("Restrict connections; internal enterprise relays rarely prompt via non-named addresses.")

        final_threat = min(threat_metrics, 100)
        safety_net = 100 - final_threat
        
        if final_threat >= 60:
            st.error("🚨 CRITICAL WARNING: Insecure Structural Integrity Recognized")
        elif final_threat >= 25:
            st.warning("⚠️ PROFILE ALERT: Suspicious Configuration Framework Detected")
        else:
            st.success("🛡️ SCAN SYSTEM CLEAR: Domain follows standard architectural parameters")
            
        m_col1, m_col2 = st.columns(2)
        m_col1.metric("Threat Probability Index", f"{final_threat}%", delta=f"{final_threat}%", delta_color="inverse")
        m_col2.metric("Domain Pointer Node", domain if len(domain) < 25 else domain[:22] + "...")
        
        st.divider()
        t1, t2 = st.tabs(["📦 Host Structural Layout", "📑 Diagnostics Log"])
        with t1:
            st.code(f"Routing Network Protocol : {'Secure Layer (HTTPS)' if url_clean.startswith('https://') else 'Cleartext (HTTP)'}\nResolved Registry Host  : {domain}\nStructural File Path    : {path or '/'}")
        with t2:
            if not reasons: st.info("Analysis completed; zero anomalous design patterns triggered.")
            for r in reasons: st.error(f"• {r}")
    else:
        st.info("Awaiting interactive URL input context to drive core heuristic engines.")

# --- APPLICATION MASTER CONTROL LAYOUT ---
def main():
    st.set_page_config(
        page_title="AI Cyber Security Hub",
        page_icon="🛡️",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Sidebar Navigation Control Center
    with st.sidebar:
        st.markdown("# 🛡️ Control Center")
        st.caption("Enterprise Defensive Suite v4.2")
        st.divider()
        
        # Sleek, highly reliable selectbox component for tab management
        app_mode = st.selectbox(
            "Select Diagnostic Target Engine",
            ["📧 Email Threat Analyzer", "🔐 Password Cryptographic Hub", "🌐 URL Vector Analytics"]
        )
        
        st.divider()
        st.markdown("### 📊 System Context")
        st.info(f"System Time: {datetime.now().strftime('%Y-%m-%d')}\nPerimeter: Active Secure")

    # Workspace Execution Mapping
    if app_mode == "📧 Email Threat Analyzer":
        render_email_scanner()
    elif app_mode == "🔐 Password Cryptographic Hub":
        render_password_tools()
    elif app_mode == "🌐 URL Vector Analytics":
        render_url_scanner()

if __name__ == "__main__":
    main()