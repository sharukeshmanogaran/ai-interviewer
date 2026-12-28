import os
import time
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv

from auth_ui import render_auth_page
from landing import LOGO_IMG, render_landing_page
from services.avatar_service import AvatarService, AvatarServiceError
from services.groq_service import GroqService, GroqServiceError
from services.pdf_parser import PDFValidationError, validate_and_extract

# override=True ensures updated .env values replace any stale terminal variables
load_dotenv(override=True)

st.set_page_config(page_title="AI Interviewer", layout="wide")

if "page" not in st.session_state:
    st.session_state.page = "landing"
if "is_authenticated" not in st.session_state:
    st.session_state.is_authenticated = False
if "demo_mode" not in st.session_state:
    st.session_state.demo_mode = False

requested_route = st.query_params.get("route")
if requested_route == "dashboard":
    st.session_state.page = "dashboard"
    del st.query_params["route"]

if st.session_state.page == "landing":
    render_landing_page()
    st.stop()

if st.session_state.page in {"login", "signup"}:
    if st.session_state.is_authenticated or st.session_state.demo_mode:
        st.session_state.page = "dashboard"
    else:
        render_auth_page(st.session_state.page)
        st.stop()

if st.session_state.page == "dashboard" and not (
    st.session_state.is_authenticated or st.session_state.demo_mode
):
    st.session_state.page = "login"
    render_auth_page("login")
    st.stop()

demo_screen_class = " dashboard-demo" if st.session_state.demo_mode else ""
st.markdown(f'<div class="dashboard-screen{demo_screen_class}"></div>', unsafe_allow_html=True)

_avatar_path = Path(__file__).parent / "assets" / "interviewer_avatar.png"
INTERVIEWER_AVATAR = str(_avatar_path) if _avatar_path.exists() else ":material/person:"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
.stApp:has(.dashboard-screen) {--dash-ink:#111827; --dash-body:#4B5563; --dash-muted:#6B7280; --dash-brand:#C81E1E; --dash-brand-hover:#9B1C1C; --dash-tint:#FDF2F2; --dash-line:#F2D5D5; background:#fff!important; color:var(--dash-ink); font-family:Inter,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;}
.stApp:has(.dashboard-screen) [data-testid="stAppViewContainer"], .stApp:has(.dashboard-screen) section.main, .stApp:has(.dashboard-screen) [data-testid="stMain"] {background:#fff!important; color:var(--dash-ink)!important;}
.stApp:has(.dashboard-screen) [data-testid="stSidebar"], .stApp:has(.dashboard-screen) [data-testid="collapsedControl"] {display:none!important; width:0!important; visibility:hidden!important;}
.stApp:has(.dashboard-screen) [data-testid="stHeader"], .stApp:has(.dashboard-screen) [data-testid="stToolbar"], .stApp:has(.dashboard-screen) #MainMenu, .stApp:has(.dashboard-screen) [data-testid="stFooter"] {visibility:hidden; height:0; display:none;}
.stApp:has(.dashboard-screen) .block-container {max-width:1120px; padding:0 2rem 2.5rem;}
.stApp:has(.dashboard-screen) [data-testid="stVerticalBlock"] {gap:.75rem;}
.stApp:has(.dashboard-screen) p, .stApp:has(.dashboard-screen) label, .stApp:has(.dashboard-screen) [data-testid="stMarkdownContainer"] {color:var(--dash-body);}
.stApp:has(.dashboard-screen) [data-testid="stMarkdownContainer"] h1, .stApp:has(.dashboard-screen) [data-testid="stMarkdownContainer"] h2, .stApp:has(.dashboard-screen) [data-testid="stMarkdownContainer"] h3 {color:var(--dash-ink);}
.stApp:has(.dashboard-screen) [data-testid="stButton"] > button, .stApp:has(.dashboard-screen) [data-testid="stFormSubmitButton"] > button {min-height:43px; border:1px solid var(--dash-brand); border-radius:8px; background:var(--dash-brand); color:#fff!important; font-weight:600; box-shadow:none; transition:background-color .15s ease,border-color .15s ease;}
.stApp:has(.dashboard-screen) [data-testid="stButton"] > button:hover, .stApp:has(.dashboard-screen) [data-testid="stFormSubmitButton"] > button:hover {border-color:var(--dash-brand-hover); background:var(--dash-brand-hover); color:#fff!important;}
.stApp:has(.dashboard-screen) [data-testid="stButton"] > button[kind="secondary"] {border-color:var(--dash-line); background:#fff; color:var(--dash-body)!important;}
.stApp:has(.dashboard-screen) [data-testid="stButton"] > button[kind="secondary"]:hover {border-color:var(--dash-brand); background:var(--dash-tint); color:var(--dash-brand-hover)!important;}
.stApp:has(.dashboard-screen) [data-testid="stTextInput"] input, .stApp:has(.dashboard-screen) [data-testid="stTextArea"] textarea {min-height:44px; border-color:#E5B8B8; border-radius:8px; background:#fff; color:var(--dash-ink);}
.stApp:has(.dashboard-screen) [data-testid="stTextInput"] input:focus, .stApp:has(.dashboard-screen) [data-testid="stTextArea"] textarea:focus {border-color:var(--dash-brand); box-shadow:0 0 0 3px rgba(200,30,30,.12);}
.stApp:has(.dashboard-screen) [data-testid="stFileUploaderDropzone"] {border:1px dashed #E5B8B8; border-radius:9px; background:#FAFAFA;}
.stApp:has(.dashboard-screen) [data-testid="stFileUploaderDropzone"]:hover {border-color:var(--dash-brand); background:var(--dash-tint);}
.stApp:has(.dashboard-screen) [data-testid="stFileUploaderDropzone"] button {border:1px solid #E5B8B8; border-radius:7px; background:#fff; color:#9B1C1C;}
.stApp:has(.dashboard-screen) [data-testid="stFileUploaderDropzone"] button:hover {border-color:var(--dash-brand); background:var(--dash-tint); color:var(--dash-brand-hover);}
.stApp:has(.dashboard-screen) [data-testid="stChatInput"] textarea {border-color:#E5B8B8; border-radius:10px; background:#fff; color:var(--dash-ink);}
.stApp:has(.dashboard-screen) [data-testid="stChatInput"] textarea:focus {border-color:var(--dash-brand); box-shadow:0 0 0 3px rgba(200,30,30,.12);}
.stApp:has(.dashboard-screen) [data-testid="stChatInput"] button {color:var(--dash-brand);}
.stApp:has(.dashboard-screen) [data-testid="stChatInput"] button:hover {background:var(--dash-tint); color:var(--dash-brand-hover);}
.stApp:has(.dashboard-screen) [data-testid="stDownloadButton"] button {border:1px solid var(--dash-brand); border-radius:8px; background:var(--dash-brand); color:#fff!important;}
.stApp:has(.dashboard-screen) [data-testid="stDownloadButton"] button:hover {border-color:var(--dash-brand-hover); background:var(--dash-brand-hover); color:#fff!important;}
.stApp:has(.dashboard-screen) .hero {border:0; border-bottom:1px solid var(--dash-line); border-radius:0; padding:.35rem 0 .7rem; background:#fff; margin:0 0 .9rem;}
.stApp:has(.dashboard-screen) .hero h1 {margin:0; color:var(--dash-ink); font-size:1.28rem; font-weight:700;}
.stApp:has(.dashboard-screen) .hero p {margin:.2rem 0 0; color:var(--dash-muted); font-size:.82rem;}
.stApp:has(.dashboard-screen) .card {border:1px solid var(--dash-line); border-radius:10px; padding:1.05rem; background:#fff; height:100%; box-shadow:0 4px 16px rgba(17,24,39,.045);}
.stApp:has(.dashboard-screen) .score {font-size:3rem; font-weight:800; text-align:center; color:var(--dash-brand);}
.stApp:has(.dashboard-screen) .metric-label {text-align:center; color:var(--dash-muted); font-size:.82rem;}
.stApp:has(.dashboard-screen) [data-testid="stChatMessage"] {border:1px solid var(--dash-line); border-radius:12px; background:#fff; box-shadow:0 2px 8px rgba(17,24,39,.025);}
.stApp:has(.dashboard-screen) [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {color:var(--dash-body); line-height:1.65;}
.stApp:has(.dashboard-screen) [data-testid="stChatMessage"] [data-testid="stChatMessageAvatar"] img {width:38px; height:38px; border:2px solid #F2D5D5; border-radius:50%; object-fit:cover;}
.stApp:has(.dashboard-screen) [data-testid="stChatMessage"] [data-testid="stChatMessageAvatar"] svg {color:var(--dash-brand);}
.stApp:has(.dashboard-screen) [data-testid="stChatMessage"] [data-testid="stChatMessageName"] {color:var(--dash-ink); font-size:.8rem; font-weight:700;}
.stApp:has(.dashboard-screen) [data-testid="stMetric"] {padding:.8rem; border:1px solid var(--dash-line); border-radius:9px; background:#FFFBFB;}
.stApp:has(.dashboard-screen) [data-testid="stMetricValue"] {color:var(--dash-brand);}
.stApp:has(.dashboard-screen) [data-testid="stExpander"] {border:1px solid var(--dash-line); border-radius:9px; background:#fff;}
.stApp:has(.dashboard-screen) h1, .stApp:has(.dashboard-screen) h2, .stApp:has(.dashboard-screen) h3 {color:var(--dash-ink); letter-spacing:-.02em;}
.stApp:has(.dashboard-screen) [data-testid="stIFrame"] {overflow:hidden; border:1px solid var(--dash-line); border-radius:10px;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar {padding:.45rem 0; border-bottom:1px solid var(--dash-line); background:#fff;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar [data-testid="stHorizontalBlock"] {display:flex; flex-direction:row; flex-wrap:nowrap; align-items:center; justify-content:space-between; gap:.7rem;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar [data-testid="column"] {min-width:0;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar [data-testid="column"]:last-child {display:flex; justify-content:flex-end;}
.stApp:has(.dashboard-screen) .setup-brand {display:flex; align-items:center; gap:.65rem; color:var(--dash-ink);}
.stApp:has(.dashboard-screen) .brand-photo {display:block; flex:0 0 34px; width:34px; height:34px; border:2px solid var(--dash-brand); border-radius:50%; object-fit:cover;}
.stApp:has(.dashboard-screen) .setup-brand-title {font-size:.96rem; font-weight:700; line-height:1.3; letter-spacing:-.02em;}
.stApp:has(.dashboard-screen) .setup-brand-subtitle {color:var(--dash-muted); font-size:.75rem; line-height:1.4;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar [data-testid="stButton"] > button {min-height:36px; border:1px solid var(--dash-line); background:#fff; color:var(--dash-body)!important; font-size:.78rem; font-weight:600;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar [data-testid="stButton"] > button:hover {border-color:var(--dash-brand); color:var(--dash-brand)!important; background:var(--dash-tint);}
.stApp:has(.dashboard-screen) .st-key-text_mode_card, .stApp:has(.dashboard-screen) .st-key-video_mode_card {height:100%; padding:1.25rem; border:1px solid var(--dash-line); border-radius:10px; background:#fff; box-shadow:0 4px 16px rgba(17,24,39,.04);}
.stApp:has(.dashboard-screen) .st-key-text_mode_card h3, .stApp:has(.dashboard-screen) .st-key-video_mode_card h3 {margin-top:0;}
.stApp:has(.dashboard-screen) [data-testid="stChatInput"] {margin-top:.7rem;}
.stApp:has(.dashboard-screen) [data-testid="stChatInput"] textarea {min-height:48px;}
.stApp:has(.dashboard-screen) [data-testid="stSpinner"] {color:var(--dash-brand);}
.stApp:has(.dashboard-screen) [data-testid="stSpinner"] p {color:var(--dash-muted); font-size:.84rem;}
.stApp:has(.dashboard-screen) [data-testid="stProgressBar"] > div > div {background:var(--dash-brand);}
.stApp:has(.setup-screen) {background: #FAFAFA; color: #111827; font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;}
.stApp:has(.setup-screen) header[data-testid="stHeader"], .stApp:has(.setup-screen) [data-testid="stFooter"] {visibility: hidden; height: 0;}
.stApp:has(.setup-screen) [data-testid="stToolbar"] {display: none;}
.stApp:has(.setup-screen) .block-container {max-width: 1080px; padding: 0 2rem 2rem;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar {box-sizing: border-box; max-width: 1080px; margin: 0 auto; padding: 18px 0; border-bottom: 1px solid #F2D5D5; background: #fff;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar [data-testid="stHorizontalBlock"] {display: flex; flex-direction: row; flex-wrap: nowrap; align-items: center; justify-content: space-between;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar [data-testid="column"]:last-child {display: flex; justify-content: flex-end;}
.stApp:has(.dashboard-screen) .setup-brand {display: flex; align-items: center; gap: .75rem; color: #111827;}
.stApp:has(.dashboard-screen) .brand-photo {display: block; flex: 0 0 34px; width: 34px; height: 34px; border: 2px solid #C81E1E; border-radius: 50%; object-fit: cover;}
.stApp:has(.dashboard-screen) .setup-brand-title {font-size: 1rem; font-weight: 700; line-height: 1.35; letter-spacing: -.02em;}
.stApp:has(.dashboard-screen) .setup-brand-subtitle {color: #6B7280; font-size: .79rem; line-height: 1.45;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar [data-testid="stButton"] > button {min-height: 38px; border: 1px solid #F2D5D5; background: #fff; color: #374151; font-weight: 600;}
.stApp:has(.dashboard-screen) .st-key-setup-topbar [data-testid="stButton"] > button:hover {border-color: #C81E1E; color: #9B1C1C; background: #FDF2F2;}
.stApp:has(.setup-screen) [data-testid="stHorizontalBlock"]:has(.st-key-setup-form-card) {align-items: stretch;}
.stApp:has(.setup-screen) [data-testid="stHorizontalBlock"]:has(.st-key-setup-form-card) {align-items: stretch; gap: 1.35rem;}
.stApp:has(.setup-screen) .st-key-setup-form-card {box-sizing: border-box; min-height: 460px; padding: 32px 36px; border: 1px solid #EFEFEF; border-top: 3px solid #C81E1E; border-radius: 16px; background: #fff; box-shadow: 0 8px 30px rgba(17,24,39,.04);}
.stApp:has(.setup-screen) .st-key-setup-info-card {box-sizing: border-box; display: flex; min-height: 460px; padding: 32px; border: 1px solid #F2D5D5; border-radius: 16px; background: #FDF2F2;}
.stApp:has(.setup-screen) .setup-card-heading {margin: 0 0 .35rem; color: #111827; font-size: 1.35rem; font-weight: 700; letter-spacing: -.02em;}
.stApp:has(.setup-screen) .setup-card-helper {margin: 0 0 1rem; color: #6b7280; font-size: .88rem; line-height: 1.5;}
.stApp:has(.setup-screen) .st-key-setup-info-card h3 {margin: .3rem 0 1rem; color: #111827; font-size: 1.25rem;}
.stApp:has(.setup-screen) .setup-info-content {display: flex; width: 100%; min-height: 394px; flex-direction: column;}
.stApp:has(.setup-screen) .setup-eyebrow {color: #C81E1E; font-size: 11px; font-weight: 700; letter-spacing: .08em;}
.stApp:has(.setup-screen) [data-testid="stTextInput"] label, .stApp:has(.setup-screen) [data-testid="stFileUploader"] label {color: #4b5563; font-size: .88rem; font-weight: 600;}
.stApp:has(.setup-screen) [data-testid="stTextInput"] input {min-height: 44px; border: 1px solid #E5B8B8; border-radius: 6px; background: #fff; color: #111827;}
.stApp:has(.setup-screen) [data-testid="stTextInput"] input:focus {border-color: #C81E1E; box-shadow: 0 0 0 3px rgba(200,30,30,.12);}
.stApp:has(.setup-screen) [data-testid="stFileUploaderDropzone"] {box-sizing: border-box; min-height: 0; overflow: visible; padding: 20px; border: 1px dashed #E5B8B8; border-radius: 8px; background: #FAFAFA;}
.stApp:has(.setup-screen) [data-testid="stFileUploaderDropzone"]:hover {border-color: #C81E1E; background: #FDF2F2;}
.stApp:has(.setup-screen) [data-testid="stFileUploaderDropzone"] button {border: 1px solid #E5B8B8; border-radius: 6px; background: #fff; color: #9B1C1C;}
.stApp:has(.setup-screen) [data-testid="stFileUploaderDropzone"] button:hover {border-color: #C81E1E; background: #FDF2F2; color: #9B1C1C;}
.stApp:has(.setup-screen) [data-testid="stFileUploaderDropzoneInstructions"] {color: #4b5563;}
.stApp:has(.setup-screen) [data-testid="stFileUploaderDropzoneInstructions"] > div:nth-child(2) {display: none !important;}
.stApp:has(.setup-screen) .upload-helper {margin: -.25rem 0 .45rem; color: #6b7280; font-size: .76rem;}
.stApp:has(.setup-screen) [data-testid="stFormSubmitButton"] > button {min-height: 46px; border: 1px solid #C81E1E; border-radius: 6px; background: #C81E1E; color: #fff; font-weight: 600;}
.stApp:has(.setup-screen) [data-testid="stFormSubmitButton"] > button:hover {border-color: #9B1C1C; background: #9B1C1C; color: #fff;}
.stApp:has(.setup-screen) .setup-steps {position: relative; display: grid; gap: .72rem;}
.stApp:has(.setup-screen) .setup-steps:before {position: absolute; top: 16px; bottom: 16px; left: 15px; width: 1px; background: #F2D5D5; content: "";}
.stApp:has(.setup-screen) .setup-step {display: flex; align-items: flex-start; gap: .8rem; color: #374151; font-size: .88rem; line-height: 1.4;}
.stApp:has(.setup-screen) .setup-step-copy {display: grid; gap: .15rem; padding-top: .1rem;}
.stApp:has(.setup-screen) .setup-step-copy strong {color: #111827; font-size: .9rem; font-weight: 650;}
.stApp:has(.setup-screen) .setup-step-copy span {color: #6b7280; font-size: .78rem; line-height: 1.45;}
.stApp:has(.setup-screen) .setup-step-number {position: relative; z-index: 1; display: inline-flex; flex: 0 0 32px; align-items: center; justify-content: center; width: 32px; height: 32px; border-radius: 50%; background: #FDF2F2; color: #C81E1E; font-size: .72rem; font-weight: 700;}
.stApp:has(.setup-screen) .setup-info-footer {display: flex; flex-wrap: wrap; gap: .5rem; margin-top: auto; padding-top: 1rem; border-top: 1px solid #F2D5D5;}
.stApp:has(.setup-screen) .setup-info-pill {padding: .42rem .6rem; border: 1px solid #E5B8B8; border-radius: 999px; background: #fff; color: #9B1C1C; font-size: .73rem; font-weight: 600;}
.stApp:has(.setup-screen) .setup-meta-row {display: flex; justify-content: space-between; align-items: center; gap: .8rem; color: #6b7280; font-size: .82rem;}
.stApp:has(.setup-screen) .setup-meta-row strong {color: #4b5563; font-weight: 600;}
@media (max-width: 700px) {
    .stApp:has(.dashboard-screen) .block-container {padding: 0 1rem 2rem;}
    .stApp:has(.setup-screen) .st-key-setup-form-card, .stApp:has(.setup-screen) .st-key-setup-info-card {min-height: 0; padding: 1.5rem;}
    .stApp:has(.setup-screen) .setup-info-content {min-height: 0;}
}
@media (max-width: 760px) {
    .stApp:has(.setup-screen) [data-testid="stHorizontalBlock"]:has(.st-key-setup-form-card) {flex-direction: column;}
    .stApp:has(.setup-screen) [data-testid="stHorizontalBlock"]:has(.st-key-setup-form-card) > [data-testid="column"] {width: 100% !important; flex: 1 1 100% !important;}
    .stApp:has(.setup-screen) .st-key-setup-form-card, .stApp:has(.setup-screen) .st-key-setup-info-card {width: 100%;}
}
.stApp:has(.dashboard-demo) {
    --demo-bg:#0B0F19;
    --demo-surface:#111827;
    --demo-input:#0F172A;
    --demo-text:#F9FAFB;
    --demo-copy:#9CA3AF;
    --demo-label:#D1D5DB;
    --demo-border:rgba(255,255,255,.10);
    --demo-red:#DC2626;
    --demo-red-hover:#C81E1E;
    background:radial-gradient(ellipse at 18% 30%,rgba(200,30,30,.14),transparent 48%),var(--demo-bg)!important;
    color:var(--demo-text)!important;
    font-family:Inter,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
}
.stApp:has(.dashboard-demo) [data-testid="stAppViewContainer"],
.stApp:has(.dashboard-demo) section.main,
.stApp:has(.dashboard-demo) [data-testid="stMain"] {background:transparent!important;color:var(--demo-text)!important;}
.stApp:has(.dashboard-demo) .block-container {background:transparent!important;color:var(--demo-text)!important;}
.stApp:has(.dashboard-demo) p,
.stApp:has(.dashboard-demo) label,
.stApp:has(.dashboard-demo) [data-testid="stMarkdownContainer"],
.stApp:has(.dashboard-demo) [data-testid="stFileUploaderDropzoneInstructions"] {color:var(--demo-copy)!important;}
.stApp:has(.dashboard-demo) h1,
.stApp:has(.dashboard-demo) h2,
.stApp:has(.dashboard-demo) h3,
.stApp:has(.dashboard-demo) [data-testid="stMarkdownContainer"] h1,
.stApp:has(.dashboard-demo) [data-testid="stMarkdownContainer"] h2,
.stApp:has(.dashboard-demo) [data-testid="stMarkdownContainer"] h3 {color:var(--demo-text)!important;}
.stApp:has(.dashboard-demo) .st-key-setup-topbar {border-color:var(--demo-border);background:rgba(17,24,39,.72);}
.stApp:has(.dashboard-demo) .setup-brand,
.stApp:has(.dashboard-demo) .setup-brand-title {color:var(--demo-text);}
.stApp:has(.dashboard-demo) .setup-brand-subtitle {color:var(--demo-copy);}
.stApp:has(.dashboard-demo) .setup-eyebrow {color:#FCA5A5;}
.stApp:has(.dashboard-demo) .upload-helper,
.stApp:has(.dashboard-demo) .setup-meta-row strong {color:var(--demo-copy);}
.stApp:has(.dashboard-demo) .st-key-setup-topbar [data-testid="stButton"] > button,
.stApp:has(.dashboard-demo) [data-testid="stButton"] > button[kind="secondary"] {
    border-color:var(--demo-border);background:rgba(255,255,255,.035);color:var(--demo-label)!important;
}
.stApp:has(.dashboard-demo) .st-key-setup-topbar [data-testid="stButton"] > button:hover,
.stApp:has(.dashboard-demo) [data-testid="stButton"] > button[kind="secondary"]:hover {
    border-color:rgba(248,113,113,.42);background:rgba(220,38,38,.10);color:var(--demo-text)!important;
}
.stApp:has(.dashboard-demo) [data-testid="stButton"] > button[kind="primary"],
.stApp:has(.dashboard-demo) [data-testid="stFormSubmitButton"] > button,
.stApp:has(.dashboard-demo) [data-testid="stDownloadButton"] button {
    border-color:var(--demo-red);background:var(--demo-red);color:#fff!important;
}
.stApp:has(.dashboard-demo) [data-testid="stButton"] > button[kind="primary"]:hover,
.stApp:has(.dashboard-demo) [data-testid="stFormSubmitButton"] > button:hover,
.stApp:has(.dashboard-demo) [data-testid="stDownloadButton"] button:hover {
    border-color:var(--demo-red-hover);background:var(--demo-red-hover);box-shadow:0 0 18px rgba(220,38,38,.24);
}
.stApp:has(.dashboard-demo) [data-testid="stTextInput"] input,
.stApp:has(.dashboard-demo) [data-testid="stTextArea"] textarea,
.stApp:has(.dashboard-demo) [data-testid="stChatInput"] textarea {
    border-color:rgba(255,255,255,.12);background:var(--demo-input);color:var(--demo-text);
}
.stApp:has(.dashboard-demo) [data-testid="stTextInput"] input::placeholder,
.stApp:has(.dashboard-demo) [data-testid="stTextArea"] textarea::placeholder,
.stApp:has(.dashboard-demo) [data-testid="stChatInput"] textarea::placeholder {color:#748094;opacity:1;}
.stApp:has(.dashboard-demo) [data-testid="stTextInput"] input:focus,
.stApp:has(.dashboard-demo) [data-testid="stTextArea"] textarea:focus,
.stApp:has(.dashboard-demo) [data-testid="stChatInput"] textarea:focus {
    border-color:rgba(220,38,38,.72);box-shadow:0 0 0 2px rgba(220,38,38,.16);
}
.stApp:has(.dashboard-demo) [data-testid="stFileUploaderDropzone"] {
    border-color:rgba(255,255,255,.18);background:rgba(15,23,42,.72);
}
.stApp:has(.dashboard-demo) [data-testid="stFileUploaderDropzone"]:hover {border-color:var(--demo-red);background:rgba(220,38,38,.07);}
.stApp:has(.dashboard-demo) [data-testid="stFileUploaderDropzone"] button {
    border-color:var(--demo-border);background:rgba(255,255,255,.04);color:#FCA5A5;
}
.stApp:has(.dashboard-demo) .hero,
.stApp:has(.dashboard-demo) .st-key-setup-form-card,
.stApp:has(.dashboard-demo) .st-key-setup-info-card,
.stApp:has(.dashboard-demo) .card,
.stApp:has(.dashboard-demo) .st-key-text_mode_card,
.stApp:has(.dashboard-demo) .st-key-video_mode_card,
.stApp:has(.dashboard-demo) [data-testid="stChatMessage"],
.stApp:has(.dashboard-demo) [data-testid="stMetric"],
.stApp:has(.dashboard-demo) [data-testid="stExpander"] {
    border-color:var(--demo-border);background:rgba(17,24,39,.78);color:var(--demo-text);
    box-shadow:0 12px 32px rgba(0,0,0,.20);
}
.stApp:has(.dashboard-demo) .hero {border-width:0 0 1px;border-radius:0;}
.stApp:has(.dashboard-demo) .setup-card-heading,
.stApp:has(.dashboard-demo) .setup-info-content h3,
.stApp:has(.dashboard-demo) .setup-step-copy strong,
.stApp:has(.dashboard-demo) [data-testid="stChatMessage"] [data-testid="stChatMessageName"] {color:var(--demo-text);}
.stApp:has(.dashboard-demo) .setup-card-helper,
.stApp:has(.dashboard-demo) .setup-step-copy span,
.stApp:has(.dashboard-demo) .setup-step,
.stApp:has(.dashboard-demo) .setup-meta-row {color:var(--demo-copy);}
.stApp:has(.dashboard-demo) .setup-info-content {color:var(--demo-text);}
.stApp:has(.dashboard-demo) .setup-steps:before {background:var(--demo-border);}
.stApp:has(.dashboard-demo) .setup-info-footer {border-color:var(--demo-border);}
.stApp:has(.dashboard-demo) .setup-step-number,
.stApp:has(.dashboard-demo) .setup-info-pill {
    border:1px solid rgba(248,113,113,.2);background:rgba(220,38,38,.09);color:#FCA5A5;
}
.stApp:has(.dashboard-demo) [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {color:var(--demo-label);}
.stApp:has(.dashboard-demo) [data-testid="stChatMessage"] [data-testid="stChatMessageAvatar"] img {border-color:rgba(248,113,113,.35);}
.stApp:has(.dashboard-demo) [data-testid="stChatInput"] button {color:#FCA5A5;}
.stApp:has(.dashboard-demo) [data-testid="stChatInput"] button:hover {background:rgba(220,38,38,.10);color:var(--demo-text);}
.stApp:has(.dashboard-demo) [data-testid="stMetric"] [data-testid="stMetricLabel"] {color:var(--demo-copy);}
.stApp:has(.dashboard-demo) [data-testid="stMetric"] [data-testid="stMetricValue"],
.stApp:has(.dashboard-demo) .score,
.stApp:has(.dashboard-demo) .metric-label {color:#FCA5A5;}
.stApp:has(.dashboard-demo) [data-testid="stIFrame"] {border-color:var(--demo-border);}
.stApp:has(.dashboard-demo) [data-testid="stAlert"] {border-color:rgba(248,113,113,.2);background:rgba(220,38,38,.08);color:#FCA5A5;}
.stApp:has(.dashboard-demo) [data-testid="stSpinner"] p {color:var(--demo-copy);}
.stApp:has(.text-interview-screen) [data-testid="stBottom"],
.stApp:has(.text-interview-screen) [data-testid="stBottom"] > div,
.stApp:has(.text-interview-screen) .stChatInput {
    background:#0B0F19!important;
    border-top:1px solid rgba(255,255,255,.08)!important;
}
.stApp:has(.text-interview-screen) [data-testid="stBottom"] > div {box-shadow:none!important;}
.stApp:has(.text-interview-screen) .stChatInput textarea {
    border:1px solid rgba(255,255,255,.12)!important;
    border-radius:10px!important;
    background:#111827!important;
    color:#F9FAFB!important;
}
.stApp:has(.text-interview-screen) .stChatInput textarea::placeholder {color:#9CA3AF!important;opacity:1;}
.stApp:has(.text-interview-screen) .stChatInput button {
    border:1px solid rgba(255,255,255,.12)!important;
    background:#111827!important;
    color:#F9FAFB!important;
}
.stApp:has(.text-interview-screen) .stChatInput button:hover {
    border-color:rgba(248,113,113,.42)!important;
    background:#1F2937!important;
    color:#FFFFFF!important;
}
.stApp:has(.text-interview-screen) .st-key-text-interview-actions {margin-top:1.35rem;}
.stApp:has(.text-interview-screen) .st-key-text-interview-actions [data-testid="stHorizontalBlock"] {
    align-items:center;
    gap:.55rem!important;
}
.stApp:has(.text-interview-screen) .st-key-text-interview-actions [data-testid="stButton"] > button {
    min-height:38px;
    padding:.35rem .7rem;
    white-space:nowrap;
}
</style>
""", unsafe_allow_html=True)

if "stage" not in st.session_state:
    st.session_state.stage = "setup"
if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []


def reset_app():
    auth_context = {
        "page": "dashboard",
        "is_authenticated": st.session_state.get("is_authenticated", False),
        "demo_mode": st.session_state.get("demo_mode", False),
    }
    if st.session_state.get("auth_user"):
        auth_context["auth_user"] = st.session_state.auth_user
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state.update(auth_context)
    st.rerun()


def sign_out():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state.is_authenticated = False
    st.session_state.demo_mode = False
    st.session_state.pop("auth_user", None)
    st.session_state.page = "login"


def build_score_markdown(score: dict) -> str:
    strengths = "\n".join(f"- {item}" for item in score["strengths"])
    improvements = "\n".join(f"- {item}" for item in score["improvements"])
    return f"""# AI Interview Score Card

**Candidate:** {st.session_state.name}  
**Target Role:** {st.session_state.role}

## Overall Score: {score['overall_score']}/100

| Category | Score |
|---|---:|
| Technical Skills | {score['technical_skills']}/10 |
| Communication | {score['communication']}/10 |
| Role Fit | {score['role_fit']}/10 |

## Strengths
{strengths}

## Areas to Improve
{improvements}
"""


if st.session_state.stage == "setup":
    st.markdown('<div class="setup-screen"></div>', unsafe_allow_html=True)
    with st.container(key="setup-topbar"):
        brand_col, actions_col = st.columns([3, 2], vertical_alignment="center")
        with brand_col:
            st.markdown(
                f'<div class="setup-brand">{LOGO_IMG}<span><span class="setup-brand-title">AI Interviewer</span><br/><span class="setup-brand-subtitle">Resume-aware mock interview workspace</span></span></div>',
                unsafe_allow_html=True,
            )
        with actions_col:
            home_col, exit_col = st.columns([1.25, 1], gap="small", vertical_alignment="center")
            with home_col:
                if st.button("← Back to home", key="setup_back_home"):
                    st.session_state.page = "landing"
                    st.rerun()
            with exit_col:
                exit_label = "Sign out" if st.session_state.is_authenticated else "Exit demo"
                st.button(exit_label, key="setup_sign_out", on_click=sign_out)
else:
    with st.container(key="setup-topbar"):
        brand_col, actions_col = st.columns([3, 2], vertical_alignment="center")
        with brand_col:
            st.markdown(
                f'<div class="setup-brand">{LOGO_IMG}<span><span class="setup-brand-title">AI Interviewer</span><br/><span class="setup-brand-subtitle">Resume-aware mock interview workspace</span></span></div>',
                unsafe_allow_html=True,
            )
        with actions_col:
            home_col, exit_col = st.columns([1.25, 1], gap="small", vertical_alignment="center")
            with home_col:
                if st.button("← Back to home", key="dashboard_back_home"):
                    st.session_state.page = "landing"
                    st.rerun()
            with exit_col:
                exit_label = "Sign out" if st.session_state.is_authenticated else "Exit demo"
                st.button(exit_label, key="dashboard_sign_out", on_click=sign_out)

# --------------------------- SETUP ---------------------------
if st.session_state.stage == "setup":
    left, right = st.columns([58, 42], gap="large", vertical_alignment="top")
    with left:
        with st.container(key="setup-form-card"):
            st.markdown(
                '<h2 class="setup-card-heading">Start your session</h2><p class="setup-card-helper">Enter your target role and upload your resume to tailor the questions.</p>',
                unsafe_allow_html=True,
            )
            with st.form("setup_form", clear_on_submit=False):
                name_col, role_col = st.columns(2, gap="medium")
                with name_col:
                    name = st.text_input("Full name", placeholder="Enter full name")
                with role_col:
                    role = st.text_input("Target role", placeholder="Enter target role")
                resume = st.file_uploader("Upload resume (PDF)", type=["pdf"])
                st.markdown('<div class="upload-helper">PDF only • Max 5 MB</div>', unsafe_allow_html=True)
                submitted = st.form_submit_button("Analyze resume", use_container_width=True)

        if submitted:
            if not name.strip():
                st.error("Please enter your name.")
            elif not role.strip():
                st.error("Please enter the role you are preparing for.")
            else:
                try:
                    resume_text = validate_and_extract(resume)
                    groq = GroqService()
                    with st.spinner("Reading your resume and preparing the interview..."):
                        summary = groq.analyze_resume(name.strip(), role.strip(), resume_text)
                    st.session_state.name = name.strip()
                    st.session_state.role = role.strip()
                    st.session_state.resume_text = resume_text
                    st.session_state.resume_summary = summary
                    st.session_state.stage = "mode"
                    st.rerun()
                except PDFValidationError as exc:
                    st.error(str(exc))
                except GroqServiceError:
                    st.error("We couldn't prepare your interview. Please try again in a moment.")

    with right:
        with st.container(key="setup-info-card"):
            st.markdown(
                '''<div class="setup-info-content"><span class="setup-eyebrow">WHAT TO EXPECT</span><h3>Session Blueprint</h3><div class="setup-steps"><div class="setup-step"><span class="setup-step-number">01</span><div class="setup-step-copy"><strong>Enter your details</strong><span>Set your name and target role.</span></div></div><div class="setup-step"><span class="setup-step-number">02</span><div class="setup-step-copy"><strong>Upload a PDF resume</strong><span>Questions adapt to your real projects.</span></div></div><div class="setup-step"><span class="setup-step-number">03</span><div class="setup-step-copy"><strong>Choose text or video</strong><span>Complete a focused 5-minute mock interview.</span></div></div><div class="setup-step"><span class="setup-step-number">04</span><div class="setup-step-copy"><strong>Receive a scorecard</strong><span>Review feedback, skill gaps, and one next project.</span></div></div></div><div class="setup-info-footer"><span class="setup-info-pill">PDF • Max 5 MB</span><span class="setup-info-pill">~5 min session</span></div></div>''',
                unsafe_allow_html=True,
            )

# --------------------------- MODE ---------------------------
elif st.session_state.stage == "mode":
    st.subheader(f"Welcome, {st.session_state.name}")
    st.caption("Choose how you want to practice")

    with st.expander("Resume interview briefing", expanded=False):
        st.markdown(st.session_state.resume_summary)

    text_col, video_col = st.columns(2, gap="large")
    with text_col:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### Text Interview")
        st.write("Chat with Siddhu, your interview partner, who asks focused questions and thoughtful follow-ups.")
        if st.button("Start Text Interview", use_container_width=True, type="primary"):
            try:
                groq = GroqService()
                with st.spinner("Siddhu is preparing your first question..."):
                    first_question = groq.start_interview(
                        st.session_state.name,
                        st.session_state.role,
                        st.session_state.resume_summary,
                    )
                st.session_state.chat_messages = [{"role": "assistant", "content": first_question}]
                st.session_state.stage = "text"
                st.rerun()
            except GroqServiceError:
                st.error("We couldn't start the interview. Please try again in a moment.")
        st.markdown("</div>", unsafe_allow_html=True)

    with video_col:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### Video Interview")
        st.write("Enter a live avatar session using your resume and target role as context.")
        if st.button("Start Video Interview", use_container_width=True):
            try:
                avatar = AvatarService()
                with st.spinner("Creating your Beyond Presence session..."):
                    session = avatar.create_session(
                        st.session_state.name,
                        st.session_state.role,
                        st.session_state.resume_summary,
                    )
                st.session_state.avatar_session = session
                st.session_state.avatar_url = avatar.find_embed_url(session)
                st.session_state.stage = "video"
                st.rerun()
            except AvatarServiceError:
                st.error("We couldn't start the video interview. Please check your setup or try again.")
        st.markdown("</div>", unsafe_allow_html=True)

    if st.button("← Start over"):
        reset_app()

# --------------------------- TEXT ---------------------------
elif st.session_state.stage == "text":
    st.markdown('<div class="text-interview-screen" aria-hidden="true"></div>', unsafe_allow_html=True)
    st.subheader(f"Interview with Siddhu — {st.session_state.role}")

    for message in st.session_state.chat_messages:
        is_interviewer = message["role"] == "assistant"
        speaker = "Siddhu" if is_interviewer else "You"
        avatar = INTERVIEWER_AVATAR if is_interviewer else ":material/person:"
        with st.chat_message(speaker, avatar=avatar):
            st.markdown(message["content"])

    user_answer = st.chat_input("Type your answer")
    if user_answer:
        st.session_state.chat_messages.append({"role": "user", "content": user_answer.strip()})
        try:
            groq = GroqService()
            model_messages = [{"role": m["role"], "content": m["content"]} for m in st.session_state.chat_messages]
            with st.chat_message("Siddhu", avatar=INTERVIEWER_AVATAR):
                with st.spinner("Siddhu is typing..."):
                    time.sleep(1.2)
                    next_question = groq.get_next_question(model_messages)
            st.session_state.chat_messages.append({"role": "assistant", "content": next_question})
            st.rerun()
        except GroqServiceError:
            st.error("We couldn't prepare the next question. Please try again in a moment.")

    with st.container(key="text-interview-actions"):
        end_col, video_col, spacer_col = st.columns([1.2, 1.4, 5.4], gap="small")
        with end_col:
            if st.button("End Interview", type="primary", use_container_width=True):
                st.session_state.stage = "score"
                st.rerun()
        with video_col:
            if st.button("Switch to Video", use_container_width=True):
                try:
                    avatar = AvatarService()
                    with st.spinner("Creating your video session..."):
                        session = avatar.create_session(
                            st.session_state.name,
                            st.session_state.role,
                            st.session_state.resume_summary,
                        )
                    st.session_state.avatar_session = session
                    st.session_state.avatar_url = avatar.find_embed_url(session)
                    st.session_state.stage = "video"
                    st.rerun()
                except AvatarServiceError:
                    st.error("We couldn't start the video interview. Please check your setup or try again.")

# --------------------------- VIDEO ---------------------------
elif st.session_state.stage == "video":
    st.subheader(f"Video Interview — {st.session_state.role}")

    avatar_url = st.session_state.get("avatar_url")
    if avatar_url:
        components.iframe(avatar_url, height=620, scrolling=True)
    else:
        st.warning("The video session is not available right now. Please try again or switch to text.")

    st.markdown("#### Interview transcript")
    st.caption("Paste or summarize the avatar conversation if your video provider does not return a transcript automatically.")
    avatar_transcript = st.text_area("Transcript", height=180, key="avatar_transcript")

    left, middle, right = st.columns([1, 1, 1])
    with left:
        if st.button("End Interview", type="primary"):
            if avatar_transcript.strip():
                st.session_state.avatar_transcript_text = avatar_transcript.strip()
            else:
                session = st.session_state.get("avatar_session", {})
                transcript = session.get("transcript") or session.get("conversation")
                if isinstance(transcript, list):
                    transcript = "\n".join(str(item) for item in transcript)
                st.session_state.avatar_transcript_text = str(transcript or "Candidate completed a live avatar interview. No provider transcript was available.")
            st.session_state.stage = "score"
            st.rerun()
    with middle:
        if st.button("Switch to Text Interview"):
            st.session_state.stage = "mode"
            st.rerun()
    with right:
        if st.button("Start Over"):
            reset_app()

# --------------------------- SCORE ---------------------------
elif st.session_state.stage == "score":
    transcript_parts = []
    if st.session_state.get("avatar_transcript_text"):
        transcript_parts.append("Avatar Interview Transcript:\n" + st.session_state.avatar_transcript_text)
    elif st.session_state.chat_messages:
        for message in st.session_state.chat_messages:
            speaker = "Candidate" if message["role"] == "user" else "Interviewer"
            transcript_parts.append(f"{speaker}: {message['content']}")

    transcript = "\n".join(transcript_parts)

    if "score" not in st.session_state:
        try:
            groq = GroqService()
            with st.spinner("Evaluating the complete interview..."):
                st.session_state.score = groq.score_interview(
                    st.session_state.name,
                    st.session_state.role,
                    st.session_state.resume_summary,
                    transcript,
                )
        except GroqServiceError:
            st.error("We couldn't evaluate this interview. Please try again in a moment.")

    if "score" in st.session_state:
        score = st.session_state.score
        st.subheader("Your Interview Score Card")

        top_left, top_right = st.columns([0.7, 1.3], gap="large")
        with top_left:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown(f'<div class="score">{score["overall_score"]}</div>', unsafe_allow_html=True)
            st.markdown('<div class="metric-label">OVERALL SCORE / 100</div>', unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with top_right:
            c1, c2, c3 = st.columns(3)
            c1.metric("Technical Skills", f'{score["technical_skills"]}/10')
            c2.metric("Communication", f'{score["communication"]}/10')
            c3.metric("Role Fit", f'{score["role_fit"]}/10')

        strengths_col, improvements_col = st.columns(2, gap="large")
        with strengths_col:
            st.markdown('<div class="card"><h3>Strengths</h3>', unsafe_allow_html=True)
            for item in score["strengths"]:
                st.markdown(f"- {item}")
            st.markdown("</div>", unsafe_allow_html=True)
        with improvements_col:
            st.markdown('<div class="card"><h3>Areas to improve</h3>', unsafe_allow_html=True)
            for item in score["improvements"]:
                st.markdown(f"- {item}")
            st.markdown("</div>", unsafe_allow_html=True)

        markdown_report = build_score_markdown(score)
        st.download_button(
            "Download Score Card",
            data=markdown_report,
            file_name="ai_interviewer_score_card.md",
            mime="text/markdown",
            use_container_width=True,
        )

    actions_left, actions_right = st.columns(2)
    with actions_left:
        if st.button("Practice Again", use_container_width=True):
            reset_app()
    with actions_right:
        if st.button("Return to Mode Selection", use_container_width=True):
            st.session_state.stage = "mode"
            st.session_state.pop("score", None)
            st.session_state.pop("avatar_transcript_text", None)
            st.rerun()