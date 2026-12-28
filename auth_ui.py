import streamlit as st

from auth_service import AccountError, AccountStore
from landing import LOGO_IMG


AUTH_CSS = """
<style>
.stApp:has(.auth-screen) {
  --auth-bg:#0B0F19; --auth-card:#111827; --auth-input:#0F172A;
  --auth-white:#F9FAFB; --auth-copy:#9CA3AF; --auth-label:#D1D5DB;
  --auth-border:rgba(255,255,255,.10); --auth-red:#DC2626; --auth-red-hover:#C81E1E;
  min-height:100vh; overflow-x:hidden;
  background:radial-gradient(ellipse at 18% 52%,rgba(200,30,30,.14),transparent 48%),var(--auth-bg);
  color:var(--auth-white);
  font-family:Inter,system-ui,sans-serif;
}
.stApp:has(.auth-screen) [data-testid="stHeader"],
.stApp:has(.auth-screen) [data-testid="stToolbar"],
.stApp:has(.auth-screen) #MainMenu,
.stApp:has(.auth-screen) [data-testid="stFooter"] {visibility:hidden;height:0;display:none;}
.stApp:has(.auth-screen) [data-testid="stMainBlockContainer"] {max-width:none;padding:0!important;}
.stApp:has(.auth-screen) .block-container {
  display:flex;align-items:center;justify-content:center;width:100%;max-width:none;
  min-height:100vh;margin:0;padding:0!important;box-sizing:border-box;
}
.stApp:has(.auth-screen) .block-container > [data-testid="stVerticalBlock"] {
  width:100%;gap:0!important;
}
.stApp:has(.auth-screen) [data-testid="stHorizontalBlock"]:has(.st-key-auth-card) {
  display:flex;align-items:center;justify-content:center;gap:2rem!important;
  width:calc(100% - 3rem);max-width:1000px;min-height:100vh;margin:0 auto;padding:24px 0;
  box-sizing:border-box;
}
.stApp:has(.auth-screen) [data-testid="stHorizontalBlock"]:has(.st-key-auth-card) > [data-testid="column"] {
  display:flex;align-items:center;justify-content:center;box-sizing:border-box;
  width:auto!important;min-width:0;flex:1 1 0%!important;padding:0!important;
}
.stApp:has(.auth-screen) .st-key-auth-hero {width:100%;background:transparent;}
.auth-intro {
  position:relative;isolation:isolate;display:flex;width:100%;min-height:0;
  box-sizing:border-box;flex-direction:column;justify-content:center;padding:clamp(1rem,3vh,2rem);
  border:1px solid rgba(255,255,255,.06);border-radius:16px;
  background:rgba(11,15,25,.35);color:var(--auth-white);
}
.auth-intro:before {
  position:absolute;inset:-1px;z-index:-1;pointer-events:none;border-radius:inherit;
  background:radial-gradient(ellipse at 8% 82%,rgba(200,30,30,.13),transparent 58%);
  content:"";
}
.auth-brand {
  display:flex;align-items:center;gap:10px;margin-bottom:clamp(.85rem,2.4vh,1.6rem);
  color:var(--auth-white);font-size:.98rem;font-weight:700;white-space:nowrap;
}
.auth-brand .brand-photo {
  width:36px;height:36px;flex:0 0 36px;border:1px solid rgba(220,38,38,.7);
  border-radius:50%;object-fit:cover;
}
.auth-kicker {
  display:inline-flex;align-self:flex-start;padding:.42rem .68rem;
  border:1px solid rgba(248,113,113,.2);border-radius:999px;
  background:rgba(220,38,38,.08);color:#FCA5A5;font-size:.64rem;
  font-weight:700;letter-spacing:.085em;text-transform:uppercase;
}
.auth-intro h1 {
  max-width:460px;margin:.8rem 0 .7rem;color:var(--auth-white);
  font-size:clamp(2rem,3.3vw,2.9rem);font-weight:750;line-height:1.06;
  letter-spacing:-.045em;word-break:normal!important;overflow-wrap:normal!important;white-space:normal!important;
}
.auth-intro h1 span {
  background:linear-gradient(100deg,#FCA5A5 0%,#EF4444 55%,#B91C1C 100%);
  background-clip:text;-webkit-background-clip:text;color:transparent;
}
.auth-intro p {max-width:440px;margin:0;color:var(--auth-copy);font-size:.9rem;line-height:1.55;}
.auth-benefits {display:grid;gap:.45rem;margin-top:.9rem;color:#D1D5DB;font-size:.82rem;}
.auth-benefits span {display:flex;align-items:center;gap:.55rem;}
.auth-check {
  display:grid;width:20px;height:20px;flex:0 0 20px;place-items:center;
  border:1px solid rgba(248,113,113,.32);border-radius:50%;
  background:rgba(220,38,38,.1);color:#FCA5A5;font-size:.75rem;font-weight:700;
}
.stApp:has(.auth-screen) [data-testid="stHorizontalBlock"]:has(.st-key-auth-card) > [data-testid="column"]:last-child {
  padding:0!important;background:transparent;
}
.stApp:has(.auth-screen) .st-key-auth-card {
  width:100%!important;max-width:420px!important;min-width:0!important;box-sizing:border-box;
  margin:0 auto;padding:clamp(1.1rem,2.5vh,1.55rem)!important;
  border:1px solid rgba(255,255,255,.10);border-radius:16px;
  background:linear-gradient(145deg,rgba(255,255,255,.055),rgba(255,255,255,.025));
  box-shadow:0 24px 70px rgba(0,0,0,.32);
}
.stApp:has(.auth-screen) .st-key-auth-card [data-testid="stVerticalBlock"] {gap:.42rem;}
.stApp:has(.auth-screen) [data-testid="stForm"] [data-testid="stVerticalBlock"] {gap:.35rem;}
.auth-card-title {
  margin:0 0 .15rem;color:#F9FAFB;font-size:1.55rem;font-weight:750;
  letter-spacing:-.035em;word-break:normal!important;overflow-wrap:normal!important;white-space:normal!important;
}
.auth-card-copy {margin:0 0 .4rem;color:#9CA3AF;font-size:.82rem;line-height:1.4;}
.stApp:has(.auth-screen) .st-key-auth-toggle [data-testid="stHorizontalBlock"] {gap:.4rem!important;}
.stApp:has(.auth-screen) .st-key-auth-toggle [data-testid="stButton"] > button,
.stApp:has(.auth-screen) .st-key-auth-toggle [data-testid="stBaseButton-primary"],
.stApp:has(.auth-screen) .st-key-auth-toggle [data-testid="stBaseButton-secondary"] {
  min-height:36px;padding:.35rem .65rem;border-radius:8px;font-size:.82rem;
}
.stApp:has(.auth-screen) .st-key-auth-toggle button[kind="primary"],
.stApp:has(.auth-screen) .st-key-auth-toggle [data-testid="stBaseButton-primary"] {
  border:1px solid #DC2626!important;background:#DC2626!important;color:#FFFFFF!important;
}
.stApp:has(.auth-screen) .st-key-auth-toggle button[kind="secondary"],
.stApp:has(.auth-screen) .st-key-auth-toggle [data-testid="stBaseButton-secondary"] {
  border:1px solid rgba(255,255,255,.12)!important;background:rgba(255,255,255,.025)!important;color:#9CA3AF!important;
}
.stApp:has(.auth-screen) [data-testid="stTextInput"] label {
  color:#D1D5DB;font-size:.76rem;font-weight:600;
}
.stApp:has(.auth-screen) [data-testid="stTextInput"],
.stApp:has(.auth-screen) [data-testid="stTextInput"] > div,
.stApp:has(.auth-screen) [data-testid="stTextInput"] input {width:100%!important;min-width:0;box-sizing:border-box;}
.stApp:has(.auth-screen) [data-testid="stTextInput"] input {
  min-height:38px;border:1px solid rgba(255,255,255,.12);border-radius:8px;
  background:#0F172A;color:#F9FAFB;
}
.stApp:has(.auth-screen) [data-testid="stTextInput"] input::placeholder {color:#748094;opacity:1;}
.stApp:has(.auth-screen) [data-testid="stTextInput"] input:focus {
  border-color:rgba(220,38,38,.72);box-shadow:0 0 0 2px rgba(220,38,38,.16);
}
.stApp:has(.auth-screen) [data-testid="stFormSubmitButton"] > button {
  min-height:39px;padding:.35rem .7rem;border:1px solid #DC2626;border-radius:8px;
  background:#DC2626;color:#FFFFFF!important;font-size:.84rem;font-weight:650;
  box-shadow:0 6px 18px rgba(220,38,38,.16);
}
.stApp:has(.auth-screen) [data-testid="stFormSubmitButton"] > button:hover {
  border-color:#C81E1E;background:#C81E1E;color:#FFFFFF!important;
  box-shadow:0 0 18px rgba(220,38,38,.26);
}
.stApp:has(.auth-screen) [data-testid="stButton"] > button {
  min-height:35px;padding:.3rem .65rem;border:1px solid rgba(255,255,255,.12);
  border-radius:8px;background:rgba(255,255,255,.025);color:#D1D5DB;font-size:.8rem;font-weight:600;
}
.stApp:has(.auth-screen) [data-testid="stButton"] > button:hover {
  border-color:rgba(248,113,113,.42);background:rgba(220,38,38,.08);color:#FFFFFF;
}
.stApp:has(.auth-screen) a {color:#FCA5A5;text-decoration:none;}
.stApp:has(.auth-screen) a:hover {color:#FFFFFF;}
.stApp:has(.auth-screen) .st-key-auth-card-actions {margin-top:.05rem;}
.auth-demo-note {margin:.15rem 0 0;color:#748094;font-size:.68rem;line-height:1.35;text-align:center;}
.stApp:has(.auth-screen) .st-key-auth_back_home {margin-top:.1rem;}
.stApp:has(.auth-screen) [data-testid="stAlert"] {
  border:1px solid rgba(248,113,113,.2);border-radius:8px;
  background:rgba(220,38,38,.08);color:#FCA5A5;
}
@media (max-height:760px) and (min-width:821px) {
  .stApp:has(.auth-screen) [data-testid="stHorizontalBlock"]:has(.st-key-auth-card) {padding:10px 0;}
  .auth-intro {padding:1rem 1.25rem;}
  .auth-brand {margin-bottom:.75rem;}
  .auth-intro h1 {margin:.55rem 0;font-size:clamp(1.85rem,3vw,2.4rem);}
  .auth-benefits {gap:.3rem;margin-top:.65rem;}
  .stApp:has(.auth-screen) .st-key-auth-card {padding:1rem!important;}
  .stApp:has(.auth-screen) .st-key-auth-card [data-testid="stVerticalBlock"] {gap:.3rem;}
  .auth-card-copy {margin-bottom:.2rem;}
}
@media (max-width:820px) {
 .stApp:has(.auth-screen) [data-testid="stHorizontalBlock"]:has(.st-key-auth-card) {flex-direction:column;}
 .stApp:has(.auth-screen) [data-testid="stHorizontalBlock"]:has(.st-key-auth-card) > [data-testid="column"] {width:100%!important; flex-basis:100%!important;}
 .stApp:has(.auth-screen) [data-testid="stHorizontalBlock"]:has(.st-key-auth-card) {width:100%;min-height:0;gap:1rem!important;padding:24px 20px;}
 .auth-intro {padding:1.5rem;}
 .auth-brand {margin-bottom:1rem;}
 .auth-intro h1 {font-size:clamp(1.9rem,6vw,2.6rem);}
 .auth-benefits {grid-template-columns:repeat(3,minmax(0,1fr));gap:.45rem;font-size:.72rem;}
 .stApp:has(.auth-screen) .st-key-auth-card {max-width:500px!important;}
}
@media (max-width:520px) {
 .stApp:has(.auth-screen) .block-container {align-items:flex-start;}
 .stApp:has(.auth-screen) [data-testid="stHorizontalBlock"]:has(.st-key-auth-card) {padding:18px 14px;gap:14px!important;}
 .auth-intro {padding:1.2rem;}
 .auth-brand {margin-bottom:.8rem;font-size:.9rem;}
 .auth-brand .brand-photo {width:32px;height:32px;flex-basis:32px;}
 .auth-intro p {font-size:.86rem;}
 .auth-benefits {grid-template-columns:1fr;gap:.4rem;margin-top:.75rem;}
 .stApp:has(.auth-screen) .st-key-auth-card {padding:1rem!important;}
}
</style>
"""


def _establish_account_session(account: dict) -> None:
    _clear_session_state()
    st.session_state.is_authenticated = True
    st.session_state.demo_mode = False
    st.session_state.auth_user = account
    st.session_state.page = "dashboard"


def _enter_demo() -> None:
    _clear_session_state()
    st.session_state.is_authenticated = False
    st.session_state.demo_mode = True
    st.session_state.page = "dashboard"


def _clear_session_state() -> None:
    for key in list(st.session_state.keys()):
        del st.session_state[key]


def _set_page(page: str) -> None:
    st.session_state.page = page


def _complete_signup() -> None:
    display_name = st.session_state.get("signup_name", "")
    email = st.session_state.get("signup_email", "")
    password = st.session_state.get("signup_password", "")
    confirmation = st.session_state.get("signup_password_confirm", "")
    if password != confirmation:
        st.session_state.auth_message = "Those passwords do not match."
        return
    try:
        account = AccountStore().create_account(display_name, email, password)
    except AccountError as exc:
        st.session_state.auth_message = str(exc)
        return
    _establish_account_session(account)


def _complete_login() -> None:
    email = st.session_state.get("login_email", "")
    password = st.session_state.get("login_password", "")
    account = AccountStore().authenticate(email, password)
    if account is None:
        st.session_state.auth_message = "Email or password is incorrect."
        return
    _establish_account_session(account)


def render_auth_page(mode: str = "login") -> None:
    signup = mode == "signup"
    st.markdown(AUTH_CSS, unsafe_allow_html=True)
    st.markdown('<div class="auth-screen"></div>', unsafe_allow_html=True)

    left_col, right_col = st.columns([1, 1], gap="small")
    with left_col:
        with st.container(key="auth-hero"):
            st.markdown(
                f'<section class="auth-intro"><div class="auth-brand">{LOGO_IMG}<span>AI Interviewer</span></div><span class="auth-kicker">YOUR NEXT INTERVIEW STARTS HERE</span><h1>Practice with purpose.<br>Show up <span>prepared.</span></h1><p>Build confidence with resume-aware mock interviews, thoughtful feedback, and practical next steps tailored to your target role.</p><div class="auth-benefits"><span><i class="auth-check">✓</i>Practice by text or video</span><span><i class="auth-check">✓</i>Resume-aware questions</span><span><i class="auth-check">✓</i>Actionable scorecards</span></div></section>',
                unsafe_allow_html=True,
            )

    with right_col:
        with st.container(key="auth-card"):
            title = "Create your account" if signup else "Welcome back"
            copy = "Create an account to keep your interview practice moving." if signup else "Sign in to continue to your interview workspace."
            st.markdown(
                f'<h2 class="auth-card-title">{title}</h2><p class="auth-card-copy">{copy}</p>',
                unsafe_allow_html=True,
            )
            with st.container(key="auth-toggle"):
                login_col, signup_col = st.columns(2, gap="small")
                with login_col:
                    st.button(
                        "Login",
                        key="auth_toggle_login",
                        type="primary" if not signup else "secondary",
                        use_container_width=True,
                        on_click=_set_page,
                        args=("login",),
                    )
                with signup_col:
                    st.button(
                        "Sign Up",
                        key="auth_toggle_signup",
                        type="primary" if signup else "secondary",
                        use_container_width=True,
                        on_click=_set_page,
                        args=("signup",),
                    )

            auth_message = st.session_state.pop("auth_message", None)
            if auth_message:
                st.error(auth_message)

            if signup:
                with st.form("signup_form", clear_on_submit=True):
                    display_name = st.text_input("Full name", placeholder="Enter your name", key="signup_name")
                    email = st.text_input("Email address", placeholder="Enter your email", key="signup_email")
                    password = st.text_input("Password", type="password", placeholder="At least 10 characters", key="signup_password")
                    confirmation = st.text_input("Confirm password", type="password", placeholder="Re-enter your password", key="signup_password_confirm")
                    st.form_submit_button("Create account", use_container_width=True, on_click=_complete_signup)
            else:
                with st.form("login_form", clear_on_submit=True):
                    email = st.text_input("Email address", placeholder="Enter your email", key="login_email")
                    password = st.text_input("Password", type="password", placeholder="Enter your password", key="login_password")
                    st.form_submit_button("Sign in", use_container_width=True, on_click=_complete_login)

                with st.container(key="auth-card-actions"):
                    st.button("Try Demo", key="login_try_demo", use_container_width=True, on_click=_enter_demo)
                st.markdown(
                    '<p class="auth-demo-note">Explore the interview workspace without creating an account.</p>',
                    unsafe_allow_html=True,
                )
            st.button("Back to home", key="auth_back_home", on_click=_set_page, args=("landing",))