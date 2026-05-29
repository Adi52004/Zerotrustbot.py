import streamlit as st
import time
import re

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ZeroTrust AI Assistant",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>

/* ---------------- GLOBAL ---------------- */

html, body, [data-testid="stAppViewContainer"] {
    background: #f5f7fa;
    color: #1f2937;
    font-family: 'Segoe UI', sans-serif;
}

/* ---------------- SIDEBAR ---------------- */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #ffffff 0%, #eef2f7 100%) !important;
    border-right: 1px solid #d1d5db;
    padding-top: 10px;
}

/* Sidebar Cards */

.sidebar-section {
    background: #ffffff;
    border: 1px solid #d6dce5;
    border-radius: 14px;
    padding: 16px;
    margin-bottom: 16px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    transition: 0.2s ease-in-out;
}

.sidebar-section:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}

.sidebar-section h4 {
    color: #111827;
    margin-bottom: 12px;
    font-size: 0.95rem;
}

.sidebar-section li {
    color: #4b5563;
    font-size: 0.83rem;
    margin-bottom: 6px;
}

/* ---------------- HEADER ---------------- */

.zt-header {
    background: linear-gradient(135deg, #ffffff 0%, #e5e7eb 100%);
    border: 1px solid #d1d5db;
    border-radius: 18px;
    padding: 28px 32px;
    margin-bottom: 22px;
    text-align: center;
    box-shadow: 0 4px 20px rgba(0,0,0,0.06);
}

.zt-header h1 {
    color: #111827;
    font-size: 2.1rem;
    margin-bottom: 8px;
}

.zt-header p {
    color: #4b5563;
    font-size: 0.95rem;
}

/* ---------------- PILLS ---------------- */

.pill-row {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 10px;
    margin-top: 18px;
}

.pill {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    color: #374151;
    border-radius: 18px;
    padding: 6px 14px;
    font-size: 0.78rem;
    transition: 0.2s;
}

.pill:hover {
    background: #e5e7eb;
    transform: scale(1.04);
}

/* ---------------- CHAT ---------------- */

.user-label,
.bot-label {
    font-size: 0.72rem;
    color: #6b7280;
    margin-bottom: 4px;
}

.user-label {
    text-align: right;
}

.user-bubble {
    background: linear-gradient(135deg, #dbeafe, #bfdbfe);
    border-radius: 16px 16px 4px 16px;
    padding: 14px 18px;
    margin: 8px 0 8px 70px;
    color: #111827;
    border: 1px solid #93c5fd;
    box-shadow: 0 2px 6px rgba(0,0,0,0.05);
}

.bot-bubble {
    background: #ffffff;
    border-radius: 16px 16px 16px 4px;
    padding: 14px 18px;
    margin: 8px 70px 8px 0;
    color: #1f2937;
    border: 1px solid #d1d5db;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}

.bot-bubble strong {
    color: #2563eb;
}

/* ---------------- BUTTONS ---------------- */

.stButton > button {
    background: #ffffff !important;
    color: #1f2937 !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 10px !important;
    font-size: 0.83rem !important;
    padding: 8px 12px !important;
    transition: all 0.2s ease !important;
    width: 100%;
    text-align: left !important;
}

.stButton > button:hover {
    background: #e5e7eb !important;
    border-color: #9ca3af !important;
    transform: translateY(-1px);
}

/* ---------------- INPUT ---------------- */

[data-testid="stTextInput"] input {
    background: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 12px !important;
    color: #111827 !important;
    font-size: 0.95rem !important;
    padding: 10px !important;
}

/* ---------------- METRICS ---------------- */

[data-testid="metric-container"] {
    background: #ffffff;
    border: 1px solid #d1d5db;
    padding: 12px;
    border-radius: 14px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.05);
}

/* ---------------- THREAT BADGES ---------------- */

.threat-badge {
    display: inline-block;
    padding: 4px 10px;
    border-radius: 12px;
    font-size: 0.74rem;
    font-weight: bold;
    margin: 4px 2px;
}

.critical {
    background: #fee2e2;
    color: #b91c1c;
    border: 1px solid #ef4444;
}

.high {
    background: #fef3c7;
    color: #b45309;
    border: 1px solid #f59e0b;
}

.medium {
    background: #e5e7eb;
    color: #374151;
    border: 1px solid #9ca3af;
}

/* ---------------- SCROLLBAR ---------------- */

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #f3f4f6;
}

::-webkit-scrollbar-thumb {
    background: #cbd5e1;
    border-radius: 8px;
}

::-webkit-scrollbar-thumb:hover {
    background: #9ca3af;
}

</style>
""", unsafe_allow_html=True)

# ── Sidebar ──────────────────────────────────────────────────────────────
with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding: 10px 0 20px 0;">
        <div style="font-size:2.5rem;">🔐</div>
        <div style="color:#111827; font-weight:700; font-size:1.1rem;">
            ZeroTrust AI
        </div>
        <div style="color:#6b7280; font-size:0.78rem;">
            Cybersecurity Assistant
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-section">
        <h4>⚡ Quick Questions</h4>
        <ul style="padding-left:16px;">
            <li>What is Zero Trust?</li>
            <li>Explain MFA</li>
            <li>What is Microsegmentation?</li>
            <li>Benefits of Zero Trust</li>
            <li>How to implement Zero Trust?</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-section">
        <h4>🛡️ Zero Trust Pillars</h4>
        <ul style="padding-left:16px;">
            <li>Verify Explicitly</li>
            <li>Least Privilege</li>
            <li>Assume Breach</li>
            <li>Continuous Monitoring</li>
            <li>Microsegmentation</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-section">
        <h4>⚠️ Threat Levels</h4>
        <span class="threat-badge critical">CRITICAL</span>
        <span class="threat-badge high">HIGH</span>
        <span class="threat-badge medium">MEDIUM</span>
    </div>
    """, unsafe_allow_html=True)

# ── Header ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="zt-header">
    <h1>🔐 Zero Trust Security Assistant</h1>
    <p>AI-Powered Cybersecurity Chatbot | Zero Trust Architecture</p>

    <div class="pill-row">
        <span class="pill">Never Trust</span>
        <span class="pill">Always Verify</span>
        <span class="pill">Least Privilege</span>
        <span class="pill">Assume Breach</span>
        <span class="pill">Microsegmentation</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Metrics ──────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Zero Trust Principles", "7")

with col2:
    st.metric("Framework", "NIST 800-207")

with col3:
    st.metric("Security Level", "HIGH")

st.markdown("---")

# ── Session State ────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Chat Function ────────────────────────────────────────────────────────
def get_response(user_input):

    user_input = user_input.lower()

    if "zero trust" in user_input:
        return "Zero Trust is a cybersecurity model based on the principle: Never Trust, Always Verify."

    elif "mfa" in user_input:
        return "MFA adds an additional layer of authentication using OTPs, biometrics, or hardware tokens."

    elif "microsegmentation" in user_input:
        return "Microsegmentation divides the network into smaller isolated zones to prevent lateral movement."

    elif "least privilege" in user_input:
        return "Least Privilege provides users with only the minimum access required."

    elif "benefits" in user_input:
        return "Zero Trust improves visibility, reduces attack surfaces, and limits breach impact."

    else:
        return "I can help with Zero Trust Architecture, MFA, IAM, Microsegmentation, and cybersecurity concepts."

# ── Chat Display ────────────────────────────────────────────────────────
for msg in st.session_state.messages:

    if msg["role"] == "user":
        st.markdown(
            f'<div class="user-label">You 👤</div>'
            f'<div class="user-bubble">{msg["content"]}</div>',
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            f'<div class="bot-label">🔐 ZeroTrust AI</div>'
            f'<div class="bot-bubble">{msg["content"]}</div>',
            unsafe_allow_html=True
        )

# ── Input Area ──────────────────────────────────────────────────────────
with st.form("chat_form", clear_on_submit=True):

    col1, col2 = st.columns([5,1])

    with col1:
        user_input = st.text_input(
            "",
            placeholder="Ask about Zero Trust Security..."
        )

    with col2:
        submit = st.form_submit_button("Send")

if submit and user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.spinner("Analyzing..."):
        time.sleep(0.5)
        response = get_response(user_input)

    st.session_state.messages.append({
        "role": "bot",
        "content": response
    })

    st.rerun()

# ── Clear Chat ──────────────────────────────────────────────────────────
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
