import base64
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


LOGO_SVG = '<svg class="brand-logo" width="28" height="28" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="28" height="28" rx="7" fill="#C81E1E"/><rect x="6.5" y="12" width="3.5" height="9" rx="1.75" fill="#FFFFFF"/><rect x="12.25" y="7" width="3.5" height="14" rx="1.75" fill="#FFFFFF"/><rect x="18" y="10" width="3.5" height="11" rx="1.75" fill="#FFFFFF"/></svg>'
LOGO_DATA_URI = "data:image/jpeg;base64," + base64.b64encode(
  (Path(__file__).parent / "assets" / "logo.jpg").read_bytes()
).decode("ascii")
LOGO_IMG = f'<img class="brand-photo" src="{LOGO_DATA_URI}" alt="AI Interviewer logo">'


LANDING_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root {
  --ink: #111827;
  --body: #4b5563;
  --muted: #6b7280;
  --blue: #C81E1E;
  --blue-hover: #9B1C1C;
  --pale-blue: #FDF2F2;
  --surface: #FAFAFA;
  --line: #F2D5D5;
}
.stApp:has(.landing-shell) {
  background: #fff;
  color: var(--ink);
  font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}
.stApp:has(.landing-shell) [data-testid="stHeader"],
.stApp:has(.landing-shell) #MainMenu,
.stApp:has(.landing-shell) [data-testid="stFooter"] {visibility: hidden; height: 0;}
.stApp:has(.landing-shell) .block-container {
  max-width: 1120px;
  padding: 0 2rem 3rem;
}
.stApp:has(.landing-shell) [data-testid="stButton"] > button {
  min-height: 44px;
  border-radius: 6px;
  border: 1px solid var(--blue);
  background: var(--blue);
  color: #fff;
  font-weight: 600;
  box-shadow: none;
  transition: background-color .15s ease, border-color .15s ease;
}
.stApp:has(.landing-shell) [data-testid="stButton"] > button:hover {
  border-color: var(--blue-hover);
  background: var(--blue-hover);
  color: #fff;
}
.stApp:has(.landing-shell) [data-testid="stButton"] > button:focus-visible {
  outline: 3px solid #E5B8B8;
  outline-offset: 2px;
}
.landing-shell { color: var(--ink); font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }
.stApp:has(.landing-shell) .st-key-landing_header {position: sticky; top: 0; z-index: 20; min-height: 68px; padding: .5rem 0; border-bottom: 1px solid var(--line); background: #fff;}
.stApp:has(.landing-shell) .st-key-landing_header [data-testid="stHorizontalBlock"] {display: flex; flex-direction: row; flex-wrap: nowrap; align-items: center; justify-content: space-between; gap: 1rem;}
.stApp:has(.landing-shell) .st-key-landing_header [data-testid="column"] {min-width: 0; justify-content: center;}
.brand {display: flex; align-items: center; gap: .65rem; color: var(--ink); font-weight: 700; font-size: .98rem; letter-spacing: -.02em; white-space: nowrap;}
.brand-logo {display: block; flex: 0 0 28px; width: 28px; height: 28px;}
.landing-links {display: flex; align-items: center; justify-content: flex-end; gap: 2rem; min-height: 44px;}
.landing-links a { color: var(--muted); text-decoration: none; font-size: .88rem; font-weight: 500; }
.landing-links a:hover { color: var(--blue); }
.stApp:has(.landing-shell) .st-key-landing_hero {position: relative; max-width: 820px; margin: 0 auto; padding: 72px 0 54px; text-align: center;}
.hero-copy, .hero-preview {position: relative; z-index: 1;}
.hero-copy {text-align: center;}
.eyebrow {display: inline-flex; align-items: center; padding: .42rem .68rem; border: 1px solid #E5B8B8; border-radius: 4px; background: var(--pale-blue); color: #9B1C1C; font-size: .74rem; font-weight: 700; letter-spacing: .04em;}
.hero-copy h1 {max-width: 820px; margin: 1.25rem auto 1rem; color: var(--ink); font-size: 3.1rem; line-height: 1.08; letter-spacing: -.03em; font-weight: 750;}
.hero-copy p {max-width: 680px; margin: 0 auto; color: var(--body); font-size: 1.05rem; line-height: 1.7;}
.stApp:has(.landing-shell) .st-key-landing_hero_cta {max-width: 500px; margin: 1.75rem auto 2.4rem; padding: 1.25rem 1.5rem; border: 1px solid #F2D5D5; border-radius: 12px; background: #fff; box-shadow: 0 8px 26px rgba(17,24,39,.07); text-align: center;}
.stApp:has(.landing-shell) .st-key-landing_hero_cta [data-testid="stButton"] {display: flex; justify-content: center;}
.stApp:has(.landing-shell) .st-key-landing_hero_cta [data-testid="stButton"] > button {min-width: 230px; min-height: 52px; border-radius: 10px; box-shadow: 0 10px 28px rgba(200,30,30,.25);}
.stApp:has(.landing-shell) .st-key-landing_hero_cta .text-link {display: inline-block; margin-top: .9rem; color: var(--muted); font-weight: 500;}
.hero-preview {max-width: 760px; margin: 0 auto; text-align: left;}
.text-link { color: var(--blue); font-weight: 600; font-size: .9rem; text-decoration: none; }
.preview-window {overflow: hidden; border: 1px solid #E5E7EB; border-top: 3px solid var(--blue); border-radius: 8px; background: #fff; box-shadow: 0 14px 36px rgba(17,24,39,.09), 0 5px 0 -2px #fff, 0 6px 0 -2px #E5E7EB;}
.preview-top { display: flex; justify-content: space-between; align-items: center; padding: .8rem 1rem; border-bottom: 1px solid var(--line); background: #fff; }
.preview-title { color: var(--ink); font-size: .78rem; font-weight: 650; }
.preview-status {color: #9B1C1C; font-size: .67rem; font-weight: 600;}
.preview-body { padding: 1.15rem; }
.preview-scoreline { display: flex; align-items: center; gap: .9rem; padding-bottom: 1rem; border-bottom: 1px solid var(--line); }
.preview-score { color: var(--blue); font-size: 2.5rem; line-height: 1; font-weight: 750; letter-spacing: -.04em; }
.preview-scoremeta { color: var(--muted); font-size: .69rem; line-height: 1.5; }
.preview-scoremeta strong { display: block; color: var(--ink); font-size: .83rem; }
.skill-bars {display: grid; grid-template-columns: 1fr; gap: .72rem; padding: 1rem 0;}
.skill-bar { color: var(--muted); font-size: .65rem; }
.skill-bar strong { display: flex; justify-content: space-between; margin-bottom: .35rem; color: var(--ink); font-size: .66rem; font-weight: 600; }
.bar-track {height: 5px; overflow: hidden; border-radius: 5px; background: #f3f4f6;}
.bar-fill { height: 100%; border-radius: 5px; background: var(--blue); }
.feedback-box {padding: .8rem; border: 1px solid #E5B8B8; border-radius: 6px; background: #FAFAFA;}
.feedback-label { color: var(--blue); font-size: .64rem; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; }
.feedback-box p { margin: .35rem 0 0; color: var(--body); font-size: .73rem; line-height: 1.55; }
.project-pill {display: flex; gap: .4rem; align-items: center; margin-top: .8rem; padding: .65rem .7rem; border: 1px solid #F2D5D5; border-left: 3px solid var(--blue); border-radius: 5px; background: var(--pale-blue); color: var(--body); font-size: .72rem;}
.project-pill strong { color: var(--ink); }
.section { padding: 4.5rem 0; }
.section-heading { max-width: 620px; margin: 0 auto 2.25rem; text-align: center; }
.section-heading h2, .showcase-copy h2 { margin: 0 0 .65rem; color: var(--ink); font-size: 2rem; line-height: 1.2; letter-spacing: -.035em; }
.section-heading p, .showcase-copy > p { margin: 0; color: var(--body); line-height: 1.7; }
.steps-band {margin: 0; padding: 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); background: #FAFAFA;}
.step-grid {display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; align-items: stretch;}
.step-card {min-height: 205px; height: 100%; padding: 1.35rem; border: 1px solid var(--line); border-radius: 7px; background: #fff;}
.step-num { color: var(--blue); font-size: .73rem; font-weight: 700; letter-spacing: .06em; }
.step-card h3, .feature-card h3 { margin: .8rem 0 .5rem; color: var(--ink); font-size: 1.04rem; letter-spacing: -.015em; }
.step-card p, .feature-card p { margin: 0; color: var(--body); font-size: .88rem; line-height: 1.65; }
.examples-band {border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); background: #FAFAFA;}
.examples-section {max-width: 1120px; margin: 0 auto;}
.example-grid {display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; align-items: stretch;}
.example-card {display: flex; min-width: 0; height: 100%; flex-direction: column; padding: .8rem; border: 1px solid var(--line); border-radius: 9px; background: #fff;}
.example-frame {position: relative; display: grid; width: 100%; aspect-ratio: 16 / 10; overflow: hidden; place-items: center; border: 1px solid #F2D5D5; border-radius: 10px; background: #fff;}
.example-caption {padding: .8rem .25rem .25rem;}
.example-caption h3 {margin: 0 0 .3rem; color: var(--ink); font-size: .98rem;}
.example-caption p {margin: 0; color: var(--body); font-size: .8rem; line-height: 1.55;}
.resume-frame {padding: 1rem; background: #FDF2F2;}
.resume-sheet {width: 86%; min-height: 84%; padding: .8rem .85rem; border: 1px solid #E5E7EB; border-radius: 6px; background: #fff; box-shadow: 0 8px 18px rgba(17,24,39,.08);}
.resume-head {display: flex; justify-content: space-between; align-items: center; padding-bottom: .45rem; border-bottom: 1px solid #EFEFEF; color: #374151; font-size: .61rem; font-weight: 650;}
.resume-pdf-tag {padding: .16rem .3rem; border-radius: 3px; background: #FDF2F2; color: #9B1C1C; font-size: .54rem;}
.resume-identity {display: flex; align-items: center; gap: .45rem; margin: .6rem 0 .45rem;}
.resume-avatar {width: 22px; height: 22px; border-radius: 50%; background: #F2D5D5;}
.resume-identity strong, .resume-identity small {display: block;}
.resume-identity strong {color: #111827; font-size: .62rem;}
.resume-identity small {margin-top: .1rem; color: #6B7280; font-size: .51rem;}
.resume-lines {display: grid; gap: .22rem; margin-bottom: .5rem;}
.resume-lines i {display: block; height: 3px; border-radius: 4px; background: #E5E7EB;}
.resume-lines i:nth-child(2) {width: 83%;}
.resume-lines i:nth-child(3) {width: 68%;}
.example-micro-label {margin-bottom: .28rem; color: #6B7280; font-size: .49rem; font-weight: 700; letter-spacing: .06em;}
.resume-chips {display: flex; flex-wrap: wrap; gap: .24rem;}
.resume-chips span {padding: .2rem .32rem; border: 1px solid #F2D5D5; border-radius: 4px; background: #FDF2F2; color: #9B1C1C; font-size: .5rem;}
.interview-frame {display: flex; flex-direction: column; align-items: stretch; padding: .75rem; background: #20242C; color: #fff;}
.interview-topline {display: flex; align-items: center; justify-content: space-between; color: #F8FAFC; font-size: .56rem;}
.live-indicator {padding: .22rem .4rem; border-radius: 4px; background: #C81E1E; color: #fff; font-size: .53rem; font-weight: 700;}
.interview-scene {display: flex; flex: 1; align-items: center; justify-content: center; gap: .9rem; min-height: 0;}
.avatar-portrait {position: relative; width: 32%; height: 78%; overflow: hidden; border: 1px solid rgba(255,255,255,.13); border-radius: 7px; background: #333945;}
.avatar-portrait:before {position: absolute; top: 20%; left: 50%; width: 26px; height: 26px; transform: translateX(-50%); border-radius: 50%; background: #D7B5A7; content: "";}
.avatar-portrait:after {position: absolute; bottom: -16%; left: 50%; width: 70px; height: 64px; transform: translateX(-50%); border-radius: 45% 45% 0 0; background: #697283; content: "";}
.interview-content {display: flex; width: 56%; height: 78%; flex-direction: column; justify-content: center;}
.waveform {display: flex; height: 20px; align-items: center; justify-content: center; gap: 3px; margin: .25rem 0 .45rem;}
.waveform i {display: block; width: 3px; border-radius: 3px; background: #E5B8B8;}
.waveform i:nth-child(4n + 1) {height: 8px;}
.waveform i:nth-child(4n + 2) {height: 14px;}
.waveform i:nth-child(4n + 3) {height: 10px;}
.waveform i:nth-child(4n) {height: 17px;}
.question-bubble {padding: .42rem .5rem; border: 1px solid rgba(255,255,255,.16); border-radius: 5px; background: #303641; color: #F8FAFC; font-size: .54rem; line-height: 1.4;}
.score-frame {padding: .7rem; background: #FAFAFA;}
.score-mini {width: 90%; padding: .65rem; border: 1px solid #E5E7EB; border-top: 3px solid #C81E1E; border-radius: 6px; background: #fff; box-shadow: 0 7px 16px rgba(17,24,39,.06);}
.score-mini-head {display: flex; align-items: center; justify-content: space-between; color: #374151; font-size: .56rem; font-weight: 650;}
.score-mini-value {margin: .4rem 0; color: #C81E1E; font-size: 1.25rem; font-weight: 750;}
.score-mini-value small {color: #6B7280; font-size: .58rem; font-weight: 500;}
.score-tags {display: flex; flex-wrap: wrap; gap: .22rem; margin: .25rem 0 .45rem;}
.score-tags span {padding: .18rem .3rem; border: 1px solid #F2D5D5; border-radius: 4px; background: #FDF2F2; color: #9B1C1C; font-size: .48rem;}
.score-next {padding: .36rem .45rem; border-left: 2px solid #C81E1E; background: #FDF2F2; color: #374151; font-size: .52rem; line-height: 1.35;}
.score-next strong {display: block; margin-bottom: .1rem; color: #111827; font-size: .54rem;}
.feature-grid {display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; align-items: stretch;}
.feature-card {display: grid; grid-template-columns: 42px 1fr; gap: 1rem; height: 100%; padding: 1.35rem; border: 1px solid var(--line); border-radius: 7px; background: #fff;}
.feature-icon { display: flex; align-items: center; justify-content: center; width: 40px; height: 40px; border-radius: 6px; background: var(--pale-blue); color: var(--blue); }
.feature-card h3 { margin-top: .15rem; }
.showcase-band { border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); background: #fff; }
.showcase-grid {display: grid; grid-template-columns: 1fr 1fr; gap: 4rem; align-items: center;}
.report-preview { padding: 1.35rem; border: 1px solid var(--line); border-radius: 8px; background: #fff; box-shadow: 0 12px 30px rgba(15,23,42,.07); }
.report-kicker { color: var(--muted); font-size: .7rem; font-weight: 600; text-transform: uppercase; letter-spacing: .06em; }
.report-preview h3 { margin: .55rem 0 1rem; color: var(--ink); font-size: 1.15rem; }
.report-score-row { display: flex; align-items: center; gap: .75rem; padding-bottom: 1rem; border-bottom: 1px solid var(--line); }
.report-score { color: var(--blue); font-size: 2rem; font-weight: 750; }
.report-score-label { color: var(--muted); font-size: .73rem; }
.report-stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: .65rem; padding: 1rem 0; }
.report-stat { padding: .65rem; border: 1px solid var(--line); border-radius: 5px; }
.report-stat span { display: block; color: var(--muted); font-size: .62rem; }
.report-stat strong { display: block; margin-top: .25rem; color: var(--ink); font-size: .9rem; }
.report-subtitle { margin: .4rem 0; color: var(--ink); font-size: .72rem; font-weight: 650; }
.skill-tags { display: flex; flex-wrap: wrap; gap: .35rem; margin: .5rem 0 .8rem; }
.skill-tags span { padding: .32rem .45rem; border: 1px solid var(--line); border-radius: 4px; color: var(--body); background: var(--surface); font-size: .65rem; }
.next-project { padding: .8rem; border-left: 3px solid var(--blue); background: var(--pale-blue); }
.next-project strong { display: block; color: var(--ink); font-size: .72rem; }
.next-project span { display: block; margin-top: .25rem; color: var(--body); font-size: .68rem; line-height: 1.45; }
.showcase-copy > p { margin-bottom: 1.25rem; }
.checklist { display: grid; gap: .9rem; padding: 0; margin: 1.3rem 0 0; list-style: none; }
.checklist li { display: flex; align-items: flex-start; gap: .65rem; color: var(--body); font-size: .9rem; line-height: 1.5; }
.check { display: inline-flex; flex: 0 0 20px; align-items: center; justify-content: center; width: 20px; height: 20px; border-radius: 50%; background: var(--pale-blue); color: var(--blue); }
.cta-band {margin: 1.25rem 0 3rem; padding: 2.5rem 1.5rem; border: 1px solid #E5B8B8; border-radius: 8px; background: var(--pale-blue); text-align: center;}
.cta-band h2 { margin: 0 0 .6rem; color: var(--ink); font-size: 1.75rem; letter-spacing: -.03em; }
.cta-band p { margin: 0; color: var(--body); line-height: 1.6; }
.cta-button-wrap { max-width: 220px; margin: 1.25rem auto 0; }
.landing-footer { display: flex; justify-content: space-between; align-items: center; padding: 1.3rem 0 .4rem; border-top: 1px solid var(--line); color: var(--muted); font-size: .8rem; }
.landing-footer .brand { font-size: .88rem; }
@media (max-width: 800px) {
  .stApp:has(.landing-shell) .block-container {padding: 0 1rem 2rem;}
  .stApp:has(.landing-shell) .st-key-landing_hero {padding: 56px 0 42px;}
  .landing-links {gap: .9rem;}
  .steps-band {margin: 0; padding: 0;}
  .step-grid { grid-template-columns: 1fr; }
  .step-card { min-height: 0; }
  .example-grid {grid-template-columns: repeat(2, minmax(0, 1fr));}
  .showcase-grid { grid-template-columns: 1fr; gap: 2rem; }
}
@media (max-width: 560px) {
  .stApp:has(.landing-shell) .st-key-landing_header {min-height: 54px; padding: 0;}
  .stApp:has(.landing-shell) .st-key-landing_header [data-testid="stHorizontalBlock"] {gap: .35rem;}
  .stApp:has(.landing-shell) .st-key-landing_header [data-testid="column"]:first-child, .stApp:has(.landing-shell) .st-key-landing_header [data-testid="column"]:last-child {flex: 1 1 auto; width: auto;}
  .landing-links {gap: .35rem;}
  .landing-links a {font-size: .64rem;}
  .example-grid {grid-template-columns: 1fr;}
  .brand {gap: .4rem; font-size: .82rem;}
  .hero-copy h1 {font-size: 2.45rem;}
  .feature-grid { grid-template-columns: 1fr; }
  .skill-bars { gap: .35rem; }
  .skill-bar, .skill-bar strong { font-size: .58rem; }
  .landing-footer { gap: .75rem; align-items: flex-start; flex-direction: column; }
}
</style>
"""


SNAP_CSS = """
<style>
.stApp:has(.snap-landing-marker) {background:#fff; color:#111827; font-family:Inter,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;}
.stApp:has(.snap-landing-marker) [data-testid="stHeader"], .stApp:has(.snap-landing-marker) [data-testid="stToolbar"], .stApp:has(.snap-landing-marker) #MainMenu, .stApp:has(.snap-landing-marker) [data-testid="stFooter"] {visibility:hidden; height:0; display:none;}
.stApp:has(.snap-landing-marker) [data-testid="stAppViewContainer"] {height:100vh; overflow:hidden;}
.stApp:has(.snap-landing-marker) section.main {height:100vh; overflow-y:auto; scroll-snap-type:y mandatory; scroll-behavior:smooth; overscroll-behavior-y:contain;}
.stApp:has(.snap-landing-marker) [data-testid="stMainBlockContainer"] {max-width:none; padding:0!important;}
.stApp:has(.snap-landing-marker) .block-container {max-width:100%!important; width:100%; padding-top:0!important; padding-left:0!important; padding-right:0!important; padding-bottom:0!important;}
.stApp:has(.snap-landing-marker) .block-container > [data-testid="stVerticalBlock"] {gap:0!important;}
.stApp:has(.snap-landing-marker) [data-testid="stMarkdownContainer"]:has(.snap-landing-marker) {height:0; margin:0; overflow:visible;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-2,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-4,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-5 {position:relative; box-sizing:border-box; display:flex; width:100%; min-height:100vh; height:auto!important; flex-direction:column; justify-content:center; align-items:center; overflow:hidden; isolation:isolate; padding:40px 32px; scroll-snap-align:start; scroll-snap-stop:always;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 {justify-content:flex-start; align-items:stretch; padding:0;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 [data-testid="stMarkdownContainer"] {box-sizing:border-box; width:100%; height:auto; margin:0; padding:0;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 [data-testid="stMarkdownContainer"] {height:auto!important; min-height:100vh; margin:0; padding:0;}
.snap-slide-inner {box-sizing:border-box; width:min(1120px,100%); margin:0 auto;}
.stApp:has(.snap-landing-marker) .brand-photo {display:block; width:36px; height:36px; flex:0 0 36px; border:2px solid #C81E1E; border-radius:50%; object-fit:cover;}
.stApp:has(.snap-landing-marker) .st-key-landing-header .brand {display:flex; align-items:center; gap:10px; color:#111827; font-size:1rem; font-weight:700; white-space:nowrap;}
.stApp:has(.snap-landing-marker) .st-key-landing-header {box-sizing:border-box; width:min(1200px,100%); height:76px; min-height:76px; margin:0 auto; padding:0 24px; border-bottom:1px solid #F3F4F6; background:#fff;}
.stApp:has(.snap-landing-marker) .st-key-landing-header [data-testid="stHorizontalBlock"] {display:flex; height:100%; flex-wrap:nowrap; align-items:center; justify-content:space-between; gap:1.25rem;}
.stApp:has(.snap-landing-marker) .st-key-landing-header [data-testid="column"]:first-child {flex:0 0 230px;}
.stApp:has(.snap-landing-marker) .st-key-landing-header [data-testid="column"]:nth-child(2) {flex:1 1 auto;}
.stApp:has(.snap-landing-marker) .st-key-landing-header [data-testid="column"]:last-child {flex:0 0 190px;}
.stApp:has(.snap-landing-marker) .st-key-landing-header [data-testid="stButton"] {display:flex; justify-content:flex-end;}
.stApp:has(.snap-landing-marker) .st-key-landing-header [data-testid="stButton"] > button {min-height:40px; padding:0 14px; border:1px solid #C81E1E; border-radius:999px; background:#C81E1E; color:#fff; font-size:.8rem; font-weight:650; white-space:nowrap;}
.stApp:has(.snap-landing-marker) .st-key-landing-header [data-testid="stButton"] > button:hover {border-color:#9B1C1C; background:#9B1C1C;}
.snap-slide-one {box-sizing:border-box; display:flex; width:100%; min-height:100vh; height:auto; flex-direction:column;}
.snap-topbar {box-sizing:border-box; display:flex; width:min(1200px,100%); height:76px; flex:0 0 76px; align-items:center; justify-content:space-between; gap:1.5rem; margin:0 auto; padding:0 24px; border-bottom:1px solid #F3F4F6;}
.snap-topbar-brand {display:flex; flex:0 0 auto; align-items:center; gap:10px; color:#111827; font-size:1rem; font-weight:700; white-space:nowrap;}
.stApp:has(.snap-landing-marker) .snap-topbar-brand .brand-photo {width:34px; height:34px; flex:0 0 34px;}
.snap-topbar-nav {display:flex; flex:1 1 auto; align-items:center; justify-content:center; gap:clamp(.65rem,2vw,1.7rem); white-space:nowrap;}
.snap-topbar-nav a {color:#6B7280; font-size:.84rem; font-weight:550; text-decoration:none;}
.snap-topbar-nav a:hover {color:#C81E1E;}
.snap-topbar-action {display:inline-flex; flex:0 0 auto; min-height:40px; align-items:center; justify-content:center; padding:0 17px; border:1px solid #C81E1E; border-radius:999px; background:#C81E1E; color:#fff; font-size:.8rem; font-weight:650; text-decoration:none; white-space:nowrap;}
.snap-topbar-action:hover {border-color:#9B1C1C; background:#9B1C1C; color:#fff;}
.snap-header {box-sizing:border-box; display:flex; width:100%; height:68px; min-height:68px; align-items:center; justify-content:space-between; gap:1.5rem; margin:0 auto; padding:0; flex-shrink:0;}
.snap-header .brand {display:flex; align-items:center; gap:10px; font-size:1rem; white-space:nowrap; flex-shrink:0;}
.snap-nav {display:flex; flex-shrink:0; align-items:center; justify-content:center; gap:clamp(.65rem,2vw,1.7rem); padding:0; white-space:nowrap;}
.snap-nav a {color:#6B7280; font-size:.84rem; font-weight:550; text-decoration:none;}
.snap-nav a:hover {color:#C81E1E;}
.snap-hero-layout {box-sizing:border-box; display:grid; width:100%!important; max-width:1200px!important; flex:1 1 auto; grid-template-columns:minmax(0,1.05fr) minmax(440px,.95fr); align-items:center; gap:56px; margin:0 auto!important; padding:40px 48px;}
.snap-hero-copy {width:100%; text-align:left;}
.snap-hero-copy-inner {width:100%; max-width:560px;}
.snap-eyebrow {display:inline-flex; align-items:center; gap:.45rem; padding:.45rem .7rem; border:1px solid #E5B8B8; border-radius:999px; background:#FDF2F2; color:#9B1C1C; font-size:.68rem; font-weight:700; letter-spacing:.09em; white-space:nowrap;}
.snap-eyebrow-dot {width:7px; height:7px; border-radius:50%; background:#C81E1E;}
.snap-eyebrow-dot {animation:eyebrow-pulse 1.8s ease-in-out infinite;}
@keyframes eyebrow-pulse {50%{box-shadow:0 0 0 5px rgba(200,30,30,.12);}}
.snap-hero-copy h1 {max-width:600px; margin:20px 0 16px; color:#111827; font-size:clamp(2.6rem,4.2vw,3.8rem); font-weight:800; line-height:1.08; letter-spacing:-.03em; word-break:normal; overflow-wrap:normal; white-space:normal;}
.snap-hero-copy h1 span {display:inline;}
.snap-hero-copy h1 span.crimson {color:#C81E1E;}
.snap-hero-copy h1 .crimson {color:#C81E1E;}
.snap-hero-copy p {max-width:520px; margin:16px 0 24px; color:#4B5563; font-size:1.08rem; line-height:1.6;}
.snap-hero-actions {display:flex; flex-wrap:wrap; align-items:center; gap:14px; margin:0 0 28px;}
.snap-primary-link {display:inline-flex; min-height:48px; align-items:center; justify-content:center; padding:0 21px; border:1px solid #C81E1E; border-radius:9px; background:#C81E1E; color:#fff; font-size:.84rem; font-weight:650; text-decoration:none; white-space:nowrap; box-shadow:0 10px 26px rgba(200,30,30,.2);}
.snap-primary-link:hover {border-color:#9B1C1C; background:#9B1C1C; color:#fff;}
.snap-action-secondary {display:inline-flex; min-height:44px; align-items:center; justify-content:center; padding:0 13px; border:1px solid #E5E7EB; border-radius:9px; background:#fff; color:#374151; font-size:.78rem; font-weight:600; text-decoration:none; white-space:nowrap;}
.snap-action-secondary:hover {border-color:#C81C1C; background:#FDF2F2; color:#9B1C1C;}
.snap-trust-strip {display:flex; flex-wrap:wrap; align-items:flex-start; gap:20px 28px; padding-top:20px; border-top:1px solid #F3F4F6;}
.snap-trust-stat {display:grid; gap:3px;}
.snap-trust-stat strong {color:#111827; font-size:.88rem; font-weight:750;}
.snap-trust-stat span {color:#6B7280; font-size:.68rem;}
.snap-interview-wrap {position:relative; box-sizing:border-box; width:100%; min-width:488px; max-width:540px; margin:0 auto;}
.snap-preview-backdrop {box-sizing:border-box; width:100%; min-width:488px; padding:16px; border:1px solid #F2D5D5; border-radius:24px; background:radial-gradient(circle at top right,#FEE2E2 0%,#FDF2F2 55%,#FFFFFF 100%);}
.snap-interview-window {position:relative; box-sizing:border-box; width:100%; min-width:440px; overflow:hidden; border:1px solid #E5E7EB; border-radius:16px; background:#fff; box-shadow:0 24px 50px rgba(17,24,39,.10);}
.snap-window-bar {display:grid; grid-template-columns:1fr auto 1fr; min-height:42px; align-items:center; padding:0 13px; border-bottom:1px solid #E5E7EB;}
.snap-window-dots {display:flex; gap:5px;}
.snap-window-dots i {width:8px; height:8px; border-radius:50%; background:#E5E7EB;}
.snap-window-title {color:#374151; font-size:.72rem; font-weight:650; text-align:center; white-space:nowrap;}
.snap-window-timer {justify-self:end; padding:.28rem .48rem; border:1px solid #F2D5D5; border-radius:999px; background:#FDF2F2; color:#9B1C1C; font-size:.65rem; font-weight:700; white-space:nowrap;}
.snap-video-stage {display:grid; grid-template-columns:1fr 1fr; gap:10px; padding:12px;}
.snap-video-tile {position:relative; display:grid; min-width:0; height:120px; overflow:hidden; place-items:center; border-radius:10px;}
.snap-ai-tile {background:#111827;}
.snap-candidate-tile {background:#DCE3EB;}
.snap-person {position:relative; width:92px; height:112px;}
.snap-person:before {position:absolute; top:5px; left:50%; width:44px; height:44px; transform:translateX(-50%); border-radius:50%; background:#D7B5A7; content:"";}
.snap-person:after {position:absolute; bottom:-16px; left:50%; width:92px; height:76px; transform:translateX(-50%); border-radius:46% 46% 10px 10px; background:#667085; content:"";}
.snap-ai-tile .snap-person:before {background:#E8C6B9;}
.snap-ai-tile .snap-person:after {background:#465064;}
.snap-ai-aura {position:absolute; width:125px; height:125px; border:1px solid rgba(255,255,255,.1); border-radius:50%; box-shadow:0 0 0 14px rgba(255,255,255,.035);}
.snap-tile-label {position:absolute; bottom:9px; left:9px; padding:.28rem .45rem; border:1px solid rgba(255,255,255,.15); border-radius:5px; background:rgba(17,24,39,.62); color:#fff; font-size:.58rem; font-weight:600;}
.snap-candidate-tile .snap-tile-label {border-color:rgba(17,24,39,.08); background:rgba(255,255,255,.78); color:#374151;}
.snap-question-panel {margin:0 12px 8px; padding:9px 11px; border:1px solid #E5E7EB; border-radius:9px; background:#fff;}
.snap-question-label {display:block; margin-bottom:.35rem; color:#C81E1E; font-size:.58rem; font-weight:750; letter-spacing:.08em; white-space:nowrap;}
.snap-question-text {color:#374151; font-size:.77rem; line-height:1.45;}
.snap-interview-status {display:flex; align-items:center; gap:.45rem; padding:8px 13px; border-top:1px solid #F3F4F6; color:#6B7280; font-size:.65rem;}
.snap-status-dot {width:7px; height:7px; border-radius:50%; background:#22A06B;}
.snap-status-dot {animation:status-pulse 1.8s ease-in-out infinite;}
@keyframes status-pulse {50%{box-shadow:0 0 0 4px rgba(34,160,107,.14);}}
.snap-avatar-svg {position:relative; z-index:1; display:block; width:74px; max-width:68%; height:86px; object-fit:contain;}
.snap-inline-score {display:flex; align-items:center; gap:.35rem; margin-left:auto; padding:.3rem .55rem; border:1px solid #F2D5D5; border-radius:6px; background:#FDF2F2; color:#6B7280; font-size:.62rem; white-space:nowrap;}
.snap-inline-score strong {color:#C81E1E; font-size:.7rem;}
.snap-feature-grid {display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:1rem;}
.snap-feature-card {min-height:190px; padding:1.35rem; border:1px solid #F2D5D5; border-radius:12px; background:#fff; box-shadow:0 10px 24px rgba(17,24,39,.045);}
.snap-feature-icon {display:grid; width:40px; height:40px; place-items:center; border-radius:10px; background:#FDF2F2; color:#C81E1E;}
.snap-feature-card h3 {margin:1rem 0 .45rem; color:#111827; font-size:1rem;}
.snap-feature-card p {margin:0; color:#4B5563; font-size:.84rem; line-height:1.6;}
.snap-quiet-link {display:inline-block; margin-top:.75rem; color:#6B7280; font-size:.84rem; text-decoration:none;}
.snap-scorecard-backdrop {position:relative; isolation:isolate; box-sizing:border-box; width:100%; padding:28px; border-radius:22px; background:#FDF2F2; background-image:radial-gradient(#E5B8B8 1px,transparent 1px); background-size:16px 16px;}
.snap-scorecard-backdrop:before {position:absolute; inset:10px -8px -8px 18px; z-index:-1; border-radius:22px; background:#FDE8E8; content:""; transform:rotate(2deg);}
.snap-scorecard {position:relative; overflow:hidden; box-sizing:border-box; width:100%; max-width:540px; margin:0 auto; padding:24px 28px; border:1px solid #E5E7EB; border-top:4px solid #C81E1E; border-radius:16px; background:#fff; box-shadow:0 20px 50px rgba(17,24,39,.08); text-align:left;}
.snap-score-head {display:flex; align-items:center; justify-content:space-between; gap:.7rem; padding:0 0 .8rem; border-bottom:1px solid #F2D5D5; color:#111827; font-size:.82rem; font-weight:700;}
.snap-score-head span:last-child {color:#6B7280; font-size:.68rem; font-weight:500; text-align:right;}
.snap-score-body {padding:.8rem 0 0;}
.snap-score-overall {display:flex; align-items:center; gap:.8rem; padding-bottom:.55rem; border-bottom:1px solid #F2D5D5;}
.snap-score-number {color:#C81E1E; font-size:2rem; font-weight:750; line-height:1;}
.snap-score-sub {color:#6B7280; font-size:.75rem;}
.snap-score-sub strong {display:block; margin-bottom:.12rem; color:#111827; font-size:.84rem;}
.snap-score-bars {display:grid; grid-template-columns:1fr; gap:.65rem; padding:.75rem 0;}
.snap-score-bar {color:#374151; font-size:.69rem;}
.snap-score-bar strong {display:flex; justify-content:space-between; margin-bottom:.3rem; font-size:.69rem;}
.snap-score-track {height:5px; overflow:hidden; border-radius:9px; background:#F3F4F6;}
.snap-score-fill {height:100%; border-radius:9px; background:#C81E1E;}
.snap-score-feedback {padding:.75rem; border:1px solid #E5E7EB; border-radius:8px; background:#FAFAFA; color:#4B5563; font-size:.75rem; line-height:1.5;}
.snap-score-next {display:flex; flex-wrap:wrap; gap:6px; margin-top:.6rem; padding:12px 14px; border-left:3px solid #C81E1E; border-radius:8px; background:#FDF2F2; color:#374151; font-size:.74rem; line-height:1.45;}
.snap-score-next strong {color:#111827;}
.snap-scroll-cue {position:absolute; bottom:10px; left:50%; margin:0; transform:translateX(-50%); color:#9B1C1C; font-size:.78rem; animation:snap-cue 1.8s ease-in-out infinite;}
@keyframes snap-cue {50%{transform:translate(-50%,5px); opacity:.65;}}
.snap-section {width:100%; max-width:1120px; margin:0 auto;}
.snap-section-heading {margin:0 auto 2rem; text-align:center;}
.snap-section-heading .snap-eyebrow {margin-bottom:.75rem;}
.snap-section-heading h2 {margin:0 auto .55rem; color:#111827; font-size:clamp(1.8rem,3vw,2.6rem); line-height:1.12; letter-spacing:-.03em;}
.snap-section-heading p {margin:0 auto; color:#6B7280; font-size:.92rem; line-height:1.6;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-2 {position:relative; z-index:2; background:#FDF2F2!important;}
.snap-timeline {position:relative; display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:1.1rem;}
.snap-tile {position:relative; z-index:1; min-height:225px; padding:1.4rem; border:1px solid #F2D5D5; border-radius:12px; background:#fff; box-shadow:0 10px 24px rgba(17,24,39,.055);}
.snap-tile-number {position:absolute; top:.6rem; right:.9rem; color:rgba(200,30,30,.12); font-size:3.5rem; font-weight:800; line-height:1;}
.snap-tile-icon {display:flex; width:38px; height:38px; align-items:center; justify-content:center; border-radius:9px; background:#FDF2F2; color:#C81E1E;}
.snap-tile h3 {position:relative; margin:1rem 0 .45rem; color:#111827; font-size:1.05rem;}
.snap-tile p {position:relative; max-width:260px; margin:0; color:#4B5563; font-size:.86rem; line-height:1.6;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3 {background:#fff;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3 #slide-3 {display:none;}
.snap-example-grid {display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:1rem;}
.snap-example {overflow:hidden; padding:.75rem; border:1px solid #F2D5D5; border-radius:12px; background:#fff; box-shadow:0 10px 28px rgba(17,24,39,.055);}
.snap-example-frame {display:flex; width:100%; aspect-ratio:16/10; align-items:center; justify-content:center; overflow:hidden; border-radius:9px;}
.snap-example-title {margin:.8rem .15rem .25rem; color:#111827; font-size:.98rem;}
.snap-example-caption {margin:0 .15rem .2rem; color:#6B7280; font-size:.78rem; line-height:1.5;}
.snap-resume-bg {background:#FDF2F2;}
.snap-resume-paper {width:78%; padding:.75rem; border:1px solid #E5E7EB; border-radius:6px; background:#fff; box-shadow:0 8px 18px rgba(17,24,39,.1);}
.snap-resume-top {display:flex; justify-content:space-between; padding-bottom:.35rem; border-bottom:1px solid #EFEFEF; color:#374151; font-size:.58rem; font-weight:650;}
.snap-resume-lines {display:grid; gap:4px; margin:.6rem 0;}
.snap-resume-lines i {height:4px; border-radius:5px; background:#E5E7EB;}
.snap-resume-lines i:nth-child(2) {width:82%;}.snap-resume-lines i:nth-child(3){width:66%;}
.snap-skill-chips {display:flex; flex-wrap:wrap; gap:.25rem;}
.snap-skill-chips span {padding:.22rem .34rem; border:1px solid #F2D5D5; border-radius:4px; background:#FDF2F2; color:#9B1C1C; font-size:.53rem;}
.snap-live-bg {display:flex; flex-direction:column; padding:.65rem; background:#20242C; color:#fff;}
.snap-live-top {display:flex; align-items:center; justify-content:space-between; font-size:.58rem;}
.snap-live-pill {padding:.25rem .4rem; border-radius:99px; background:#C81E1E; color:#fff; font-size:.52rem; font-weight:700; animation:snap-live 1.8s ease-in-out infinite;}
@keyframes snap-live {50%{box-shadow:0 0 0 4px rgba(200,30,30,.2);}}
.snap-live-content {display:flex; flex:1; align-items:center; justify-content:center; gap:.7rem;}
.snap-avatar {position:relative; width:26%; height:72%; overflow:hidden; border-radius:8px; background:#374151;}
.snap-avatar:before {position:absolute; top:18%; left:50%; width:24px; height:24px; transform:translateX(-50%); border-radius:50%; background:#D7B5A7; content:"";}
.snap-avatar:after {position:absolute; bottom:-16%; left:50%; width:60px; height:58px; transform:translateX(-50%); border-radius:45% 45% 0 0; background:#697283; content:"";}
.snap-live-right {width:62%;}
.snap-wave {display:flex; height:22px; align-items:center; justify-content:center; gap:3px; margin:.3rem 0;}
.snap-wave i {width:3px; border-radius:4px; background:#E5B8B8; animation:snap-wave 1.1s ease-in-out infinite alternate;}
.snap-wave i:nth-child(3n){height:16px;}.snap-wave i:nth-child(3n + 1){height:8px;}.snap-wave i:nth-child(3n + 2){height:12px;}
@keyframes snap-wave {to{transform:scaleY(.5); opacity:.6;}}
.snap-question {padding:.45rem; border:1px solid rgba(255,255,255,.16); border-radius:6px; background:#303641; color:#F9FAFB; font-size:.53rem; line-height:1.4;}
.snap-report-bg {background:#FAFAFA;}
.snap-report {width:82%; padding:.65rem; border:1px solid #E5E7EB; border-top:3px solid #C81E1E; border-radius:7px; background:#fff; box-shadow:0 8px 18px rgba(17,24,39,.08);}
.snap-report-head {display:flex; justify-content:space-between; color:#374151; font-size:.55rem; font-weight:650;}
.snap-report-score {margin:.35rem 0; color:#C81E1E; font-size:1.12rem; font-weight:750;}
.snap-report-score small {color:#6B7280; font-size:.55rem; font-weight:500;}
.snap-report-next {margin-top:.4rem; padding:.38rem .45rem; border-left:2px solid #C81E1E; background:#FDF2F2; color:#374151; font-size:.52rem; line-height:1.4;}
.snap-report-next strong {display:block; color:#111827;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-4 {background:#111827; color:#fff;}
.snap-dark-grid {display:grid; grid-template-columns:1fr 1.05fr; gap:4rem; align-items:center;}
.snap-dark-copy .snap-eyebrow {border-color:rgba(255,255,255,.2); background:rgba(200,30,30,.15); color:#FCA5A5;}
.snap-dark-copy h2 {margin:1rem 0 .8rem; color:#fff; font-size:clamp(2rem,4vw,3rem); line-height:1.08; letter-spacing:-.03em;}
.snap-dark-copy p {max-width:430px; color:#D1D5DB; font-size:.95rem; line-height:1.7;}
.snap-dark-list {display:grid; gap:.8rem; margin-top:1.5rem;}
.snap-dark-list span {display:flex; align-items:center; gap:.65rem; color:#F9FAFB; font-size:.88rem;}
.snap-check {display:grid; width:22px; height:22px; place-items:center; border-radius:50%; background:rgba(200,30,30,.2); color:#FCA5A5; font-weight:700;}
.snap-dark-card {padding:0;}
.snap-dark-card .snap-score-head {border-color:#E5E7EB;}
.snap-dark-card .snap-score-body {padding:1.15rem;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-5 {background:#fff;}
.snap-about-card {width:min(680px,100%); margin:0 auto; padding:36px; border:1px solid #F2D5D5; border-radius:16px; background:#fff; box-shadow:0 8px 30px rgba(17,24,39,.04); text-align:center;}
.stApp:has(.snap-landing-marker) .snap-about-card .brand-photo {width:64px; height:64px; border-width:3px; margin:0 auto 1rem;}
.snap-about-label {color:#C81E1E; font-size:.7rem; font-weight:700; letter-spacing:.09em;}
.snap-about-card h2 {margin:.55rem 0 .6rem; color:#111827; font-size:1.7rem;}
.snap-about-card p {margin:0; color:#4B5563; font-size:.91rem; line-height:1.7;}
.snap-about-divider {height:1px; margin:1.2rem 0; background:#F2D5D5;}
.snap-about-note {color:#6B7280; font-size:.8rem;}
.snap-footer {width:min(1120px,100%); margin:auto auto 0; padding-top:1rem; border-top:1px solid #F2D5D5; color:#6B7280; font-size:.76rem; text-align:center;}
.snap-dots {position:fixed; top:50%; right:20px; z-index:50; display:grid; gap:11px; transform:translateY(-50%);}
.snap-dots a {display:block; width:8px; height:8px; border:1px solid #E5B8B8; border-radius:50%; background:#fff;}
.snap-dots a[aria-current="true"], .snap-dots a:hover {border-color:#C81E1E; background:#C81E1E; transform:scale(1.25);}
@media (max-width:1199px) {
 .snap-hero-layout {max-width:760px; grid-template-columns:1fr; gap:28px; padding:32px 28px;}
 .snap-interview-wrap {width:min(540px,100%); min-width:0; justify-self:center;}
 .snap-preview-backdrop {min-width:0;}
 .snap-interview-window {min-width:0;}
}
@media (max-width:800px) {
 .stApp:has(.snap-landing-marker) .st-key-landing-slide-1,.stApp:has(.snap-landing-marker) .st-key-landing-slide-2,.stApp:has(.snap-landing-marker) .st-key-landing-slide-3,.stApp:has(.snap-landing-marker) .st-key-landing-slide-4,.stApp:has(.snap-landing-marker) .st-key-landing-slide-5 {padding:28px 22px;}
 .stApp:has(.snap-landing-marker) .st-key-landing-slide-1 {padding:0;}
 .snap-hero-layout {gap:32px; padding:32px 28px;}
 .snap-hero-copy h1 {font-size:clamp(1.9rem,4vw,2.7rem);}
 .snap-timeline {grid-template-columns:1fr; gap:.65rem;}
 .snap-tile {min-height:0; padding:1rem 1.1rem 1rem 3.8rem;}.snap-tile-icon {position:absolute; top:1rem; left:.8rem;}.snap-tile-number {top:.4rem; right:.6rem; font-size:2.4rem;}.snap-tile h3 {margin:.1rem 0 .3rem;}.snap-tile p {max-width:none;}
 .snap-example-grid {grid-template-columns:repeat(3,minmax(0,1fr)); gap:.55rem;}.snap-example {padding:.45rem;}.snap-example-title {font-size:.82rem;}.snap-example-caption {font-size:.68rem;}
 .snap-dark-grid {gap:2rem;}
 .snap-topbar {padding:0 18px; gap:.75rem;}
 .snap-topbar-brand {font-size:.9rem;}
 .snap-topbar-nav {gap:.8rem;}
 .snap-topbar-nav a {font-size:.76rem;}
 .snap-topbar-action {padding:0 12px; font-size:.72rem;}
 .snap-hero-layout {gap:28px; padding:32px 28px;}
 .snap-hero-copy h1 {font-size:clamp(2rem,4vw,3rem);}
 .snap-feature-grid {gap:.65rem;}
 .snap-feature-card {padding:1rem;}
}
@media (max-width:600px) {
 .stApp:has(.snap-landing-marker) .st-key-landing-slide-1,.stApp:has(.snap-landing-marker) .st-key-landing-slide-2,.stApp:has(.snap-landing-marker) .st-key-landing-slide-3,.stApp:has(.snap-landing-marker) .st-key-landing-slide-4,.stApp:has(.snap-landing-marker) .st-key-landing-slide-5 {min-height:100svh; padding:18px 16px;}
 .stApp:has(.snap-landing-marker) .st-key-landing-slide-1 {padding:0;}
 .snap-topbar {height:60px; flex-basis:60px; padding:0 14px; gap:.6rem;}
 .snap-topbar-brand {gap:7px; font-size:.8rem;}
 .snap-topbar-brand .brand-photo {width:30px; height:30px; flex-basis:30px;}
 .snap-topbar-nav {display:none;}
 .snap-topbar-action {min-height:36px; padding:0 12px; font-size:.7rem;}
 .snap-header {height:60px; min-height:60px; gap:.35rem; padding:0 8px;}.snap-header .brand {gap:6px; font-size:.77rem;}.snap-header .brand-photo {width:30px; height:30px; flex-basis:30px;}.snap-nav {gap:.38rem; padding-right:0;}.snap-nav a {font-size:.6rem;}
 .snap-hero-layout {grid-template-columns:1fr; gap:20px; padding:24px 18px 36px;}
 .stApp:has(.snap-landing-marker) .st-key-landing-slide-1 [data-testid="stMarkdownContainer"] {height:auto; min-height:100svh;}
 .snap-slide-one {height:auto; min-height:100svh;}
 .snap-hero-copy h1 {font-size:2rem; margin:12px 0;}
 .snap-hero-copy p {font-size:.88rem; margin:12px 0 18px;}
 .snap-hero-actions {gap:8px; margin-bottom:18px;}
 .snap-primary-link,.snap-action-secondary {min-height:42px; padding:0 12px; font-size:.72rem;}
 .snap-trust-strip {gap:12px 20px; padding-top:14px;}
 .snap-preview-backdrop {padding:12px; border-radius:16px;}
 .snap-interview-wrap,.snap-preview-backdrop,.snap-interview-window {min-width:0;}
 .snap-video-tile {height:130px;}
 .snap-scorecard-backdrop {padding:10px; border-radius:14px;}.snap-scorecard-backdrop:before {inset:5px -4px -4px 8px; border-radius:14px;}
 .snap-scorecard {padding:12px 14px; border-radius:11px;}.snap-score-head {font-size:.66rem;}.snap-score-head span:last-child {font-size:.55rem;}.snap-score-number {font-size:1.5rem;}.snap-score-sub {font-size:.62rem;}.snap-score-sub strong {font-size:.7rem;}
 .snap-score-bars {gap:.4rem; padding:.45rem 0;}.snap-score-bar,.snap-score-bar strong {font-size:.56rem;}.snap-score-feedback,.snap-score-next {font-size:.6rem; padding:.4rem .5rem;}
 .snap-timeline {gap:.5rem;}.snap-tile {padding:.75rem .8rem .75rem 3.3rem;}.snap-tile-icon {top:.8rem; left:.7rem; width:32px; height:32px;}.snap-tile h3 {font-size:.9rem;}.snap-tile p {font-size:.76rem;}
 .snap-example-grid {grid-template-columns:1fr; gap:.65rem;}.snap-example {display:grid; grid-template-columns:42% 1fr; align-items:center; gap:.55rem;}.snap-example-frame {grid-row:span 2;}.snap-example-title {margin:.2rem .15rem;}.snap-example-caption {margin:.1rem .15rem;}
 .snap-dark-grid {grid-template-columns:1fr; gap:1.2rem;}.snap-dark-copy h2 {font-size:2rem;}.snap-dark-copy p {margin:.4rem 0;}.snap-dark-list {gap:.45rem; margin-top:.8rem;}.snap-dark-list span {font-size:.78rem;}
 .snap-feature-grid {grid-template-columns:1fr; gap:.55rem;}.snap-feature-card {min-height:0; padding:.75rem;}.snap-feature-card h3 {margin:.3rem 0;}.snap-feature-card p {font-size:.72rem;}
 .snap-about-card {padding:24px 20px;}.snap-dots {right:7px; gap:8px;}.snap-dots a {width:6px; height:6px;}
}
@media (prefers-reduced-motion:reduce) { .stApp:has(.snap-landing-marker) section.main{scroll-behavior:auto;} .snap-scroll-cue,.snap-live-pill,.snap-wave i{animation:none;} }
</style>
"""


def _dashboard_button(label: str, key: str, *, primary: bool = True) -> None:
  st.button(
    label,
    key=key,
    type="primary" if primary else "secondary",
    use_container_width=False,
    on_click=_open_dashboard,
  )


def _open_dashboard() -> None:
  st.session_state.page = "dashboard"


def _begin_demo() -> None:
  for key in list(st.session_state.keys()):
    del st.session_state[key]
  st.session_state.is_authenticated = False
  st.session_state.demo_mode = True
  st.session_state.page = "dashboard"


ACTIVE_LANDING_CSS = """
<style>
.stApp:has(.snap-landing-marker) {
  --landing-ink: #111827;
  --landing-muted: #4B5563;
  --landing-surface: #F9FAFB;
  --landing-border: #E5E7EB;
  --landing-accent: #C81E1E;
  --landing-accent-hover: #991B1B;
  background: #FFFFFF;
  color: var(--landing-ink);
  font-family: Inter, system-ui, sans-serif;
}
.stApp:has(.snap-landing-marker) .block-container {
  width: 100%;
  max-width: none;
  margin: 0;
  padding: 0;
  font-family: Inter, system-ui, sans-serif;
}
.stApp:has(.snap-landing-marker) [data-testid="stHeader"],
.stApp:has(.snap-landing-marker) [data-testid="stToolbar"],
.stApp:has(.snap-landing-marker) [data-testid="stFooter"],
.stApp:has(.snap-landing-marker) #MainMenu,
.stApp:has(.snap-landing-marker) [data-testid="stHeaderActionElements"],
.stApp:has(.snap-landing-marker) a.anchor-link,
.stApp:has(.snap-landing-marker) a[data-testid="stMarkdownAnchor"],
.stApp:has(.snap-landing-marker) a[data-testid="stAnchor"] {display:none!important;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-2,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-4,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-5 {padding:0!important;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 > [data-testid="stVerticalBlock"],
.stApp:has(.snap-landing-marker) .st-key-landing-slide-2 > [data-testid="stVerticalBlock"],
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3 > [data-testid="stVerticalBlock"],
.stApp:has(.snap-landing-marker) .st-key-landing-slide-4 > [data-testid="stVerticalBlock"],
.stApp:has(.snap-landing-marker) .st-key-landing-slide-5 > [data-testid="stVerticalBlock"] {gap:0;}
.stApp:has(.snap-landing-marker) .snap-landing-marker {position:absolute;width:1px;height:1px;overflow:hidden;}
.stApp:has(.snap-landing-marker) .snap-dots {
  position:fixed;top:50%;right:18px;z-index:30;display:grid;gap:12px;
  transform:translateY(-50%);
}
.stApp:has(.snap-landing-marker) .snap-dots a {
  display:block;width:8px;height:8px;border:1px solid #9CA3AF;border-radius:50%;
  background:#FFFFFF;
}
.stApp:has(.snap-landing-marker) .snap-dots a:hover,
.stApp:has(.snap-landing-marker) .snap-dots a[aria-current="true"] {
  border-color:var(--landing-accent);background:var(--landing-accent);
}
.stApp:has(.snap-landing-marker) .ai-slide-one {
  min-height:100vh;background:#FFFFFF;
}
.stApp:has(.snap-landing-marker) .header-nav {
  display:flex;align-items:center;justify-content:center;gap:32px;
  width:100%;max-width:1160px;height:72px;box-sizing:border-box;
  margin:0 auto;padding:0 24px;border-bottom:1px solid var(--landing-border);
  white-space:nowrap;flex-wrap:nowrap;text-align:center;
}
.stApp:has(.snap-landing-marker) .ai-brand {
  display:flex;flex:0 0 auto;align-items:center;gap:10px;
  color:var(--landing-ink);font-size:1rem;font-weight:700;
}
.stApp:has(.snap-landing-marker) .ai-brand img {
  display:block;width:36px;height:36px;flex:0 0 36px;
  border:2px solid var(--landing-accent);border-radius:50%;object-fit:cover;
}
.stApp:has(.snap-landing-marker) .ai-nav-links {
  display:flex;flex:1 1 auto;align-items:center;justify-content:center;
  gap:32px;white-space:nowrap;flex-wrap:nowrap;
}
.stApp:has(.snap-landing-marker) .ai-nav-link,
.stApp:has(.snap-landing-marker) .ai-nav-link:link,
.stApp:has(.snap-landing-marker) .ai-nav-link:visited {
  color:var(--landing-muted)!important;text-decoration:none!important;
  font-size:.9rem;font-weight:500;
}
.stApp:has(.snap-landing-marker) .ai-nav-link:hover {color:var(--landing-accent)!important;}
.stApp:has(.snap-landing-marker) .ai-btn-primary,
.stApp:has(.snap-landing-marker) .ai-btn-primary:link,
.stApp:has(.snap-landing-marker) .ai-btn-primary:visited {
  display:inline-flex;min-height:42px;align-items:center;justify-content:center;
  box-sizing:border-box;padding:10px 18px!important;border:1px solid var(--landing-accent)!important;
  border-radius:8px!important;background:var(--landing-accent)!important;color:#FFFFFF!important;
  font-size:.88rem;font-weight:600;text-decoration:none!important;white-space:nowrap;
  box-shadow:none;transition:background-color .16s ease,border-color .16s ease;
}
.stApp:has(.snap-landing-marker) .ai-btn-primary:hover {
  border-color:var(--landing-accent-hover)!important;background:var(--landing-accent-hover)!important;
}
.stApp:has(.snap-landing-marker) .ai-top-cta {flex:0 0 auto;padding:10px 20px!important;}
.stApp:has(.snap-landing-marker) .ai-hero {
  display:grid;grid-template-columns:1.1fr .9fr;align-items:center;gap:48px;
  width:100%;max-width:1160px!important;min-height:calc(100vh - 72px);
  box-sizing:border-box;margin:0 auto;padding:32px 24px;
}
.stApp:has(.snap-landing-marker) .ai-copy {min-width:0;max-width:560px;}
.stApp:has(.snap-landing-marker) .ai-badge {
  display:inline-flex;align-items:center;gap:8px;padding:7px 11px;
  border:1px solid #F3D5D5;border-radius:999px;background:#FEF2F2;
  color:#991B1B;font-size:.7rem;font-weight:700;letter-spacing:.07em;
}
.stApp:has(.snap-landing-marker) .ai-badge-dot {
  width:7px;height:7px;flex:0 0 7px;border-radius:50%;background:var(--landing-accent);
}
.stApp:has(.snap-landing-marker) .ai-copy h1 {
  max-width:590px;margin:16px 0 14px;color:var(--landing-ink);
  font-size:clamp(2.4rem,4.6vw,3.4rem);font-weight:750;
  line-height:1.1;letter-spacing:-.045em;
}
.stApp:has(.snap-landing-marker) .ai-copy h1 span {color:var(--landing-accent);}
.stApp:has(.snap-landing-marker) .ai-copy p {
  max-width:520px;margin:0 0 22px;color:var(--landing-muted);
  font-size:1rem;line-height:1.6;
}
.stApp:has(.snap-landing-marker) .ai-actions {display:flex;align-items:center;margin:0 0 24px;}
.stApp:has(.snap-landing-marker) .ai-stats {
  display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;
  margin:0;padding:18px 0 0;border-top:1px solid var(--landing-border);
}
.stApp:has(.snap-landing-marker) .ai-stat {display:grid;gap:5px;}
.stApp:has(.snap-landing-marker) .ai-stat strong {color:var(--landing-ink);font-size:1rem;font-weight:700;}
.stApp:has(.snap-landing-marker) .ai-stat span {color:#6B7280;font-size:.76rem;line-height:1.35;}
.stApp:has(.snap-landing-marker) .ai-preview {
  width:100%;min-width:0;max-width:520px;justify-self:end;box-sizing:border-box;
  padding:16px;border:1px solid var(--landing-border);border-radius:18px;
  background:var(--landing-surface);box-shadow:0 20px 54px rgba(17,24,39,.10);
}
.stApp:has(.snap-landing-marker) .ai-browser {
  width:100%;overflow:hidden;border:1px solid var(--landing-border);
  border-radius:13px;background:#FFFFFF;box-shadow:0 8px 24px rgba(17,24,39,.06);
}
.stApp:has(.snap-landing-marker) .ai-card-head {
  display:grid;grid-template-columns:1fr auto 1fr;min-height:48px;
  align-items:center;padding:0 14px;border-bottom:1px solid var(--landing-border);
}
.stApp:has(.snap-landing-marker) .ai-dots {display:flex;gap:5px;}
.stApp:has(.snap-landing-marker) .ai-dots i {width:8px;height:8px;border-radius:50%;background:#D1D5DB;}
.stApp:has(.snap-landing-marker) .ai-card-title {color:#374151;font-size:.76rem;font-weight:650;text-align:center;white-space:nowrap;}
.stApp:has(.snap-landing-marker) .ai-timer {
  justify-self:end;padding:5px 8px;border:1px solid #F3D5D5;border-radius:999px;
  background:#FEF2F2;color:#991B1B;font-size:.66rem;font-weight:700;white-space:nowrap;
}
.stApp:has(.snap-landing-marker) .ai-video-grid {display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:14px;}
.stApp:has(.snap-landing-marker) .ai-video-tile {
  position:relative;display:grid;min-width:0;height:auto;aspect-ratio:16/9;overflow:hidden;
  place-items:center;border-radius:10px;background:#111827;
}
.stApp:has(.snap-landing-marker) .ai-video-candidate {background:#E5E7EB;}
.stApp:has(.snap-landing-marker) .ai-silhouette {
  position:relative;z-index:1;display:block;width:auto;height:84%;
  max-width:55%;object-fit:contain;transform:none;
}
.stApp:has(.snap-landing-marker) .ai-tile-label {
  position:absolute;bottom:8px;left:8px;padding:4px 7px;border-radius:5px;
  background:rgba(17,24,39,.72);color:#FFFFFF;font-size:.6rem;font-weight:600;
}
.stApp:has(.snap-landing-marker) .ai-video-candidate .ai-tile-label {background:rgba(255,255,255,.86);color:#374151;}
.stApp:has(.snap-landing-marker) .ai-question {
  margin:0 14px 10px;padding:11px 12px;border:1px solid var(--landing-border);
  border-radius:9px;background:#FFFFFF;
}
.stApp:has(.snap-landing-marker) .ai-question-label {
  display:block;margin-bottom:5px;color:var(--landing-accent);
  font-size:.62rem;font-weight:700;letter-spacing:.07em;
}
.stApp:has(.snap-landing-marker) .ai-question-text {color:#374151;font-size:.82rem;line-height:1.45;}
.stApp:has(.snap-landing-marker) .ai-card-footer {
  display:flex;min-height:42px;align-items:center;gap:8px;padding:0 14px;
  border-top:1px solid var(--landing-border);color:#6B7280;font-size:.68rem;
}
.stApp:has(.snap-landing-marker) .ai-green-dot {width:7px;height:7px;flex:0 0 7px;border-radius:50%;background:#16A36A;}
.stApp:has(.snap-landing-marker) .ai-score-pill {
  margin-left:auto;padding:6px 9px;border:1px solid #F3D5D5;border-radius:7px;
  background:#FEF2F2;color:#991B1B;font-size:.66rem;font-weight:650;white-space:nowrap;
}
.stApp:has(.snap-landing-marker) .snap-section {
  width:100%;max-width:1160px;box-sizing:border-box;margin:0 auto;padding:64px 24px;
  scroll-margin-top:16px;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-2,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-4 {background:var(--landing-surface)!important;}
.stApp:has(.snap-landing-marker) .snap-section-heading {max-width:680px;margin:0 auto 32px;text-align:center;}
.stApp:has(.snap-landing-marker) .snap-eyebrow {
  display:inline-flex;margin-bottom:12px;color:var(--landing-accent);
  font-size:.72rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;
}
.stApp:has(.snap-landing-marker) .snap-section-heading h2 {
  margin:0 auto 10px;color:var(--landing-ink);font-size:clamp(1.8rem,3vw,2.5rem);
  line-height:1.15;letter-spacing:-.035em;
}
.stApp:has(.snap-landing-marker) .snap-section-heading p {margin:0;color:var(--landing-muted);font-size:.98rem;line-height:1.6;}
.stApp:has(.snap-landing-marker) .snap-timeline,
.stApp:has(.snap-landing-marker) .snap-feature-grid,
.stApp:has(.snap-landing-marker) .snap-example-grid {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;}
.stApp:has(.snap-landing-marker) .snap-tile,
.stApp:has(.snap-landing-marker) .snap-feature-card,
.stApp:has(.snap-landing-marker) .snap-example {
  min-width:0;padding:22px;border:1px solid var(--landing-border);border-radius:14px;
  background:#FFFFFF;box-shadow:0 8px 24px rgba(17,24,39,.045);
}
.stApp:has(.snap-landing-marker) .snap-tile h3,
.stApp:has(.snap-landing-marker) .snap-feature-card h3,
.stApp:has(.snap-landing-marker) .snap-example-title {color:var(--landing-ink);}
.stApp:has(.snap-landing-marker) .snap-tile p,
.stApp:has(.snap-landing-marker) .snap-feature-card p,
.stApp:has(.snap-landing-marker) .snap-example-caption {color:var(--landing-muted);line-height:1.6;}
.stApp:has(.snap-landing-marker) .snap-tile-icon,
.stApp:has(.snap-landing-marker) .snap-feature-icon {background:#FEF2F2;color:var(--landing-accent);}
.stApp:has(.snap-landing-marker) .snap-example-frame {border-color:var(--landing-border);border-radius:10px;}
.stApp:has(.snap-landing-marker) .snap-dark-grid {display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:48px;}
.stApp:has(.snap-landing-marker) .snap-dark-copy h2 {color:var(--landing-ink);}
.stApp:has(.snap-landing-marker) .snap-dark-copy p,
.stApp:has(.snap-landing-marker) .snap-dark-list {color:var(--landing-muted);}
.stApp:has(.snap-landing-marker) .snap-dark-card {background:#FFFFFF;}
.stApp:has(.snap-landing-marker) .snap-about-card {
  max-width:680px;margin:0 auto;padding:40px;border:1px solid var(--landing-border);
  border-radius:16px;background:#FFFFFF;box-shadow:0 12px 34px rgba(17,24,39,.06);
  text-align:center;
}
.stApp:has(.snap-landing-marker) .snap-about-card .brand-photo {width:56px;height:56px;margin:0 auto 16px;}
.stApp:has(.snap-landing-marker) .snap-about-card h2 {color:var(--landing-ink);}
.stApp:has(.snap-landing-marker) .snap-about-card p,
.stApp:has(.snap-landing-marker) .snap-about-note {color:var(--landing-muted);line-height:1.65;}
.stApp:has(.snap-landing-marker) .snap-footer {
  max-width:1160px;margin:0 auto;padding:20px 24px;border-top:1px solid var(--landing-border);
  color:#6B7280;font-size:.82rem;text-align:center;
}
@media (max-width:1050px) {
  .stApp:has(.snap-landing-marker) .header-nav {gap:20px;}
  .stApp:has(.snap-landing-marker) .ai-nav-links {gap:20px;}
  .stApp:has(.snap-landing-marker) .ai-hero {gap:32px;}
}
@media (max-width:820px) {
  .stApp:has(.snap-landing-marker) .ai-nav-links {display:none;}
  .stApp:has(.snap-landing-marker) .header-nav {justify-content:space-between;}
  .stApp:has(.snap-landing-marker) .ai-hero {grid-template-columns:1fr;gap:34px;min-height:0;padding-top:48px;padding-bottom:48px;}
  .stApp:has(.snap-landing-marker) .ai-copy {max-width:680px;}
  .stApp:has(.snap-landing-marker) .ai-preview {justify-self:center;}
  .stApp:has(.snap-landing-marker) .snap-timeline,
  .stApp:has(.snap-landing-marker) .snap-feature-grid,
  .stApp:has(.snap-landing-marker) .snap-example-grid {grid-template-columns:repeat(2,minmax(0,1fr));}
}
@media (max-width:560px) {
  .stApp:has(.snap-landing-marker) .header-nav {height:64px;padding:0 12px;gap:10px;}
  .stApp:has(.snap-landing-marker) .ai-brand {gap:7px;font-size:.82rem;}
  .stApp:has(.snap-landing-marker) .ai-brand img {width:30px;height:30px;flex-basis:30px;}
  .stApp:has(.snap-landing-marker) .ai-top-cta {min-height:38px;padding:8px 9px!important;font-size:.66rem;}
  .stApp:has(.snap-landing-marker) .ai-hero {gap:26px;padding:36px 12px;}
  .stApp:has(.snap-landing-marker) .ai-copy h1 {font-size:clamp(2.15rem,10vw,2.8rem);}
  .stApp:has(.snap-landing-marker) .ai-copy p {font-size:.94rem;}
  .stApp:has(.snap-landing-marker) .ai-preview {padding:10px;border-radius:14px;}
  .stApp:has(.snap-landing-marker) .ai-video-grid {gap:8px;padding:10px;}
  .stApp:has(.snap-landing-marker) .ai-question {margin-right:10px;margin-left:10px;}
  .stApp:has(.snap-landing-marker) .ai-card-footer {gap:6px;padding:0 10px;font-size:.6rem;}
  .stApp:has(.snap-landing-marker) .ai-score-pill {padding:5px 6px;font-size:.57rem;}
  .stApp:has(.snap-landing-marker) .ai-tile-label {bottom:5px;left:5px;padding:3px 5px;font-size:.52rem;}
  .stApp:has(.snap-landing-marker) .snap-dots {right:8px;gap:9px;}
  .stApp:has(.snap-landing-marker) .snap-section {padding:48px 16px;}
  .stApp:has(.snap-landing-marker) .snap-timeline,
  .stApp:has(.snap-landing-marker) .snap-feature-grid,
  .stApp:has(.snap-landing-marker) .snap-example-grid,
  .stApp:has(.snap-landing-marker) .snap-dark-grid {grid-template-columns:1fr;}
  .stApp:has(.snap-landing-marker) .snap-example {display:block;}
  .stApp:has(.snap-landing-marker) .snap-example-frame {grid-row:auto;}
  .stApp:has(.snap-landing-marker) .snap-about-card {padding:28px 20px;}
  .stApp:has(.snap-landing-marker) .snap-footer {padding:18px 16px;}
}
@media (prefers-reduced-motion:reduce) {
  .stApp:has(.snap-landing-marker) *, .stApp:has(.snap-landing-marker) *::before,
  .stApp:has(.snap-landing-marker) *::after {scroll-behavior:auto!important;animation-duration:.01ms!important;}
}
.stApp:has(.snap-landing-marker) {
  --landing-ink:#F9FAFB;
  --landing-muted:#9CA3AF;
  --landing-surface:#111827;
  --landing-border:rgba(255,255,255,.10);
  --landing-accent:#DC2626;
  --landing-accent-hover:#C81E1E;
  background:#0B0F19!important;
  color:#F9FAFB!important;
  font-family:Inter,system-ui,sans-serif!important;
}
.stApp:has(.snap-landing-marker) .block-container {
  max-width:none!important;padding:0!important;background:#0B0F19!important;
  font-family:Inter,system-ui,sans-serif!important;
}
.stApp:has(.snap-landing-marker) section.main {
  background:#0B0F19!important;scroll-behavior:smooth;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-2,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-4,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-5 {
  background:#0B0F19!important;color:#F9FAFB!important;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 {
  display:block!important;min-height:100vh!important;height:auto!important;
  justify-content:initial!important;overflow:visible!important;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-2,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-4,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-5 {
  min-height:100vh;height:auto!important;justify-content:center;overflow:visible!important;
  padding:48px 0!important;scroll-snap-align:start;scroll-snap-stop:always;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 > [data-testid="stVerticalBlock"] {
  min-height:100vh;gap:0!important;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 [data-testid="stMarkdownContainer"] {
  height:auto!important;min-height:0!important;margin:0!important;padding:0!important;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 .ai-slide-one {
  position:relative;isolation:isolate;min-height:100vh;overflow:hidden;background:#0B0F19!important;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 .ai-slide-one::before {
  position:absolute;inset:0;z-index:-1;pointer-events:none;
  background:radial-gradient(ellipse at 50% 43%,rgba(200,30,30,.18),transparent 56%);
  content:"";
}
.stApp:has(.snap-landing-marker) .header-nav {
  display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);
  align-items:center;justify-content:initial;gap:24px;
  width:100%;max-width:1160px;height:60px;box-sizing:border-box;
  margin:0 auto;padding:0 24px;border-bottom:1px solid rgba(255,255,255,.08);
  white-space:nowrap;flex-wrap:nowrap;
}
.stApp:has(.snap-landing-marker) .ai-brand {
  display:flex;grid-column:1;align-items:center;gap:10px;justify-self:start;
  color:#F9FAFB!important;font-size:1rem;font-weight:700;
}
.stApp:has(.snap-landing-marker) .ai-brand img {
  display:block;width:36px;height:36px;flex:0 0 36px;
  border:2px solid #DC2626;border-radius:50%;object-fit:cover;
}
.stApp:has(.snap-landing-marker) .ai-nav-links {
  display:flex;grid-column:2;align-items:center;justify-content:center;
  gap:28px;white-space:nowrap;flex-wrap:nowrap;
}
.stApp:has(.snap-landing-marker) .ai-nav-link,
.stApp:has(.snap-landing-marker) .ai-nav-link:link,
.stApp:has(.snap-landing-marker) .ai-nav-link:visited {
  color:#9CA3AF!important;text-decoration:none!important;font-size:.88rem;font-weight:500;
}
.stApp:has(.snap-landing-marker) .ai-nav-link:hover {color:#FFFFFF!important;}
.stApp:has(.snap-landing-marker) .ai-btn-primary,
.stApp:has(.snap-landing-marker) .ai-btn-primary:link,
.stApp:has(.snap-landing-marker) .ai-btn-primary:visited {
  display:inline-flex!important;min-height:42px;align-items:center;justify-content:center;
  box-sizing:border-box;padding:9px 18px!important;border:1px solid #DC2626!important;
  border-radius:8px!important;background:#DC2626!important;color:#FFFFFF!important;
  font-size:.88rem;font-weight:600;text-decoration:none!important;white-space:nowrap;
  box-shadow:0 0 0 rgba(220,38,38,0);transition:background-color .16s ease,border-color .16s ease,box-shadow .16s ease;
}
.stApp:has(.snap-landing-marker) .ai-btn-primary:hover {
  border-color:#C81E1E!important;background:#C81E1E!important;
  box-shadow:0 0 22px rgba(220,38,38,.28);
}
.stApp:has(.snap-landing-marker) .ai-top-cta {grid-column:3;justify-self:end;padding:9px 18px!important;}
.stApp:has(.snap-landing-marker) .ai-hero {
  display:flex!important;flex-direction:column;align-items:center;justify-content:center;
  gap:12px;width:100%!important;max-width:1160px!important;min-height:calc(100vh - 60px);
  box-sizing:border-box;margin:0 auto!important;padding:18px 24px;
}
.stApp:has(.snap-landing-marker) .ai-copy {
  display:flex;flex-direction:column;align-items:center;
  width:100%;max-width:800px;min-width:0;margin:0 auto;text-align:center;
}
.stApp:has(.snap-landing-marker) .ai-badge {
  display:inline-flex;align-items:center;gap:8px;padding:7px 12px;
  border:1px solid rgba(255,255,255,.10);border-radius:999px;
  background:rgba(255,255,255,.04);color:#FCA5A5;font-size:.7rem;
  font-weight:700;letter-spacing:.08em;white-space:nowrap;
}
.stApp:has(.snap-landing-marker) .ai-badge-dot {
  width:7px;height:7px;flex:0 0 7px;border-radius:50%;background:#DC2626;
  box-shadow:0 0 12px rgba(220,38,38,.65);
}
.stApp:has(.snap-landing-marker) .ai-copy h1 {
  max-width:800px;margin:10px auto 7px;color:#F9FAFB!important;
  font-size:clamp(2.1rem,3.6vw,3.1rem);font-weight:750;line-height:1.1;
  letter-spacing:-.045em;text-align:center;
}
.stApp:has(.snap-landing-marker) .ai-copy h1 span {
  background:linear-gradient(100deg,#F87171 0%,#DC2626 60%,#B91C1C 100%);
  background-clip:text;-webkit-background-clip:text;color:transparent!important;
}
.stApp:has(.snap-landing-marker) .ai-copy p {
  max-width:680px;margin:0 auto 10px;color:#9CA3AF!important;
  font-size:.96rem;line-height:1.48;text-align:center;
}
.stApp:has(.snap-landing-marker) .ai-actions {
  display:flex;justify-content:center;align-items:center;margin:0 0 8px;
}
.stApp:has(.snap-landing-marker) .ai-actions > .ai-btn-primary {
  min-height:38px;padding:8px 16px!important;font-size:.84rem;
}
.stApp:has(.snap-landing-marker) .ai-stats {
  display:flex;align-items:center;justify-content:center;gap:0;
  width:max-content;max-width:100%;margin:0 auto;padding:0;border:0;line-height:1.25;
}
.stApp:has(.snap-landing-marker) .ai-stat {
  display:flex;align-items:baseline;gap:5px;padding:0 16px;
}
.stApp:has(.snap-landing-marker) .ai-stat + .ai-stat {border-left:1px solid rgba(255,255,255,.12);}
.stApp:has(.snap-landing-marker) .ai-stat strong {color:#F9FAFB;font-size:.82rem;font-weight:700;}
.stApp:has(.snap-landing-marker) .ai-stat span {color:#9CA3AF;font-size:.76rem;white-space:nowrap;}
.stApp:has(.snap-landing-marker) .ai-preview {
  width:100%;min-width:0;max-width:820px;justify-self:auto;box-sizing:border-box;
  margin:0 auto;padding:11px;border:1px solid rgba(255,255,255,.10);
  border-radius:14px;background:rgba(255,255,255,.03);
  box-shadow:0 22px 70px rgba(0,0,0,.32),0 0 48px rgba(200,30,30,.06);
}
.stApp:has(.snap-landing-marker) .ai-browser {
  width:100%;overflow:hidden;border:1px solid rgba(255,255,255,.10);
  border-top:1px solid rgba(248,113,113,.45);border-radius:12px;
  background:#111827;box-shadow:0 10px 34px rgba(0,0,0,.24);
}
.stApp:has(.snap-landing-marker) .ai-card-head {
  display:grid;grid-template-columns:1fr auto 1fr;min-height:36px;
  align-items:center;padding:0 12px;border-bottom:1px solid rgba(255,255,255,.08);
}
.stApp:has(.snap-landing-marker) .ai-dots {display:flex;gap:5px;}
.stApp:has(.snap-landing-marker) .ai-dots i {width:8px;height:8px;border-radius:50%;background:#374151;}
.stApp:has(.snap-landing-marker) .ai-card-title {color:#E5E7EB;font-size:.74rem;font-weight:600;text-align:center;white-space:nowrap;}
.stApp:has(.snap-landing-marker) .ai-timer {
  justify-self:end;padding:4px 8px;border:1px solid rgba(220,38,38,.28);border-radius:999px;
  background:rgba(220,38,38,.10);color:#FCA5A5;font-size:.64rem;font-weight:650;white-space:nowrap;
}
.stApp:has(.snap-landing-marker) .ai-video-grid {display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:10px;}
.stApp:has(.snap-landing-marker) .ai-video-tile {
  position:relative;display:grid;min-width:0;height:auto;aspect-ratio:16/8.5;overflow:hidden;
  place-items:center;border:1px solid rgba(255,255,255,.08);border-radius:9px;background:#0B0F19;
}
.stApp:has(.snap-landing-marker) .ai-video-candidate {background:#1F2937;}
.stApp:has(.snap-landing-marker) .ai-silhouette {
  position:relative;z-index:1;display:block;width:auto;height:82%;max-width:55%;
  object-fit:contain;transform:none;
}
.stApp:has(.snap-landing-marker) .ai-tile-label {
  position:absolute;bottom:7px;left:7px;padding:4px 7px;border:1px solid rgba(255,255,255,.1);
  border-radius:5px;background:rgba(11,15,25,.78);color:#E5E7EB;font-size:.57rem;font-weight:600;
}
.stApp:has(.snap-landing-marker) .ai-video-candidate .ai-tile-label {background:rgba(17,24,39,.78);color:#F9FAFB;}
.stApp:has(.snap-landing-marker) .ai-question {
  margin:0 10px 7px;padding:8px 10px;border:1px solid rgba(255,255,255,.09);
  border-radius:8px;background:rgba(255,255,255,.03);
}
.stApp:has(.snap-landing-marker) .ai-question-label {
  display:block;margin-bottom:4px;color:#F87171;font-size:.57rem;font-weight:700;letter-spacing:.08em;
}
.stApp:has(.snap-landing-marker) .ai-question-text {color:#D1D5DB;font-size:.74rem;line-height:1.45;}
.stApp:has(.snap-landing-marker) .ai-card-footer {
  display:flex;min-height:34px;align-items:center;gap:7px;padding:0 12px;
  border-top:1px solid rgba(255,255,255,.08);color:#9CA3AF;font-size:.62rem;
}
.stApp:has(.snap-landing-marker) .ai-green-dot {width:7px;height:7px;flex:0 0 7px;border-radius:50%;background:#34D399;}
.stApp:has(.snap-landing-marker) .ai-score-pill {
  margin-left:auto;padding:5px 8px;border:1px solid rgba(220,38,38,.25);
  border-radius:6px;background:rgba(220,38,38,.10);color:#FCA5A5;
  font-size:.61rem;font-weight:650;white-space:nowrap;
}
.stApp:has(.snap-landing-marker) .snap-section {
  width:100%;max-width:1160px;box-sizing:border-box;margin:0 auto;padding:64px 24px;
  scroll-margin-top:16px;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-2,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-4,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-5 {background:#0B0F19!important;color:#F9FAFB!important;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3 #slide-3 {
  display:block!important;width:100%;max-width:1160px;box-sizing:border-box;
  margin:48px auto 0;padding:48px 24px 0;border-top:1px solid rgba(255,255,255,.08);
}
.stApp:has(.snap-landing-marker) .snap-section-heading h2,
.stApp:has(.snap-landing-marker) .snap-tile h3,
.stApp:has(.snap-landing-marker) .snap-feature-card h3,
.stApp:has(.snap-landing-marker) .snap-example-title,
.stApp:has(.snap-landing-marker) .snap-dark-copy h2,
.stApp:has(.snap-landing-marker) .snap-about-card h2 {color:#F9FAFB!important;}
.stApp:has(.snap-landing-marker) .snap-section-heading p,
.stApp:has(.snap-landing-marker) .snap-tile p,
.stApp:has(.snap-landing-marker) .snap-feature-card p,
.stApp:has(.snap-landing-marker) .snap-example-caption,
.stApp:has(.snap-landing-marker) .snap-dark-copy p,
.stApp:has(.snap-landing-marker) .snap-dark-list,
.stApp:has(.snap-landing-marker) .snap-about-card p,
.stApp:has(.snap-landing-marker) .snap-about-note {color:#9CA3AF!important;}
.stApp:has(.snap-landing-marker) .snap-eyebrow,
.stApp:has(.snap-landing-marker) .snap-about-label {color:#F87171!important;}
.stApp:has(.snap-landing-marker) .snap-tile,
.stApp:has(.snap-landing-marker) .snap-feature-card,
.stApp:has(.snap-landing-marker) .snap-example,
.stApp:has(.snap-landing-marker) .snap-about-card,
.stApp:has(.snap-landing-marker) .snap-scorecard,
.stApp:has(.snap-landing-marker) .snap-dark-card {
  border:1px solid rgba(255,255,255,.10)!important;border-radius:14px;
  background:rgba(255,255,255,.03)!important;box-shadow:0 14px 36px rgba(0,0,0,.20);
}
.stApp:has(.snap-landing-marker) .snap-feature-icon,
.stApp:has(.snap-landing-marker) .snap-tile-icon,
.stApp:has(.snap-landing-marker) .snap-check {background:rgba(220,38,38,.12)!important;color:#F87171!important;}
.stApp:has(.snap-landing-marker) .snap-score-feedback {border-color:rgba(255,255,255,.1);background:rgba(255,255,255,.04);color:#D1D5DB;}
.stApp:has(.snap-landing-marker) .snap-score-next,
.stApp:has(.snap-landing-marker) .snap-score-next strong {color:#E5E7EB;}
.stApp:has(.snap-landing-marker) .snap-footer {border-color:rgba(255,255,255,.08);color:#6B7280;}
.stApp:has(.snap-landing-marker) .snap-dots a {border-color:#4B5563;background:#111827;}
.stApp:has(.snap-landing-marker) .snap-dots a[aria-current="true"],
.stApp:has(.snap-landing-marker) .snap-dots a:hover {border-color:#DC2626;background:#DC2626;}
@media (max-width:980px) {
  .stApp:has(.snap-landing-marker) .ai-nav-links {gap:18px;}
  .stApp:has(.snap-landing-marker) .header-nav {gap:18px;}
}
@media (max-width:900px) {
  .stApp:has(.snap-landing-marker) .ai-nav-links {display:none;}
  .stApp:has(.snap-landing-marker) .header-nav {grid-template-columns:1fr auto;}
  .stApp:has(.snap-landing-marker) .ai-top-cta {grid-column:2;}
  .stApp:has(.snap-landing-marker) .ai-hero {min-height:0;padding-top:24px;}
}
@media (max-width:640px) {
  .stApp:has(.snap-landing-marker) .header-nav {height:62px;padding:0 16px;gap:10px;}
  .stApp:has(.snap-landing-marker) .ai-brand {gap:8px;font-size:.88rem;}
  .stApp:has(.snap-landing-marker) .ai-brand img {width:31px;height:31px;flex-basis:31px;}
  .stApp:has(.snap-landing-marker) .ai-top-cta {min-height:36px;padding:7px 10px!important;font-size:.68rem;}
  .stApp:has(.snap-landing-marker) .ai-hero {gap:16px;padding:24px 16px 20px;}
  .stApp:has(.snap-landing-marker) .ai-copy h1 {margin:12px auto 9px;font-size:clamp(2.2rem,10vw,3rem);}
  .stApp:has(.snap-landing-marker) .ai-copy p {font-size:.91rem;line-height:1.5;}
  .stApp:has(.snap-landing-marker) .ai-actions {margin-bottom:12px;}
  .stApp:has(.snap-landing-marker) .ai-stats {flex-wrap:wrap;gap:6px 0;}
  .stApp:has(.snap-landing-marker) .ai-stat {padding:0 9px;}
  .stApp:has(.snap-landing-marker) .ai-stat span {font-size:.68rem;}
  .stApp:has(.snap-landing-marker) .ai-preview {padding:9px;border-radius:12px;}
  .stApp:has(.snap-landing-marker) .ai-video-grid {gap:7px;padding:8px;}
  .stApp:has(.snap-landing-marker) .ai-card-head {min-height:38px;padding:0 9px;}
  .stApp:has(.snap-landing-marker) .ai-card-title {font-size:.64rem;}
  .stApp:has(.snap-landing-marker) .ai-timer {padding:3px 5px;font-size:.58rem;}
  .stApp:has(.snap-landing-marker) .ai-tile-label {bottom:4px;left:4px;padding:3px 4px;font-size:.48rem;}
  .stApp:has(.snap-landing-marker) .ai-question {margin:0 8px 7px;padding:8px;}
  .stApp:has(.snap-landing-marker) .ai-question-text {font-size:.68rem;}
  .stApp:has(.snap-landing-marker) .ai-card-footer {gap:5px;min-height:34px;padding:0 8px;font-size:.54rem;}
  .stApp:has(.snap-landing-marker) .ai-score-pill {padding:4px 5px;font-size:.52rem;}
  .stApp:has(.snap-landing-marker) .snap-section {padding:48px 16px;}
  .stApp:has(.snap-landing-marker) .snap-timeline,
  .stApp:has(.snap-landing-marker) .snap-feature-grid,
  .stApp:has(.snap-landing-marker) .snap-example-grid,
  .stApp:has(.snap-landing-marker) .snap-dark-grid {grid-template-columns:1fr;}
  .stApp:has(.snap-landing-marker) .snap-about-card {padding:28px 20px;}
  .stApp:has(.snap-landing-marker) .st-key-landing-slide-3 #slide-3 {margin-top:36px;padding:36px 0 0;}
}
@media (max-height:820px) and (min-width:901px) {
  .stApp:has(.snap-landing-marker) .ai-hero {gap:8px;padding-top:10px;padding-bottom:10px;}
  .stApp:has(.snap-landing-marker) .ai-copy h1 {margin:7px auto 5px;font-size:clamp(2.1rem,3.6vw,3.1rem);}
  .stApp:has(.snap-landing-marker) .ai-copy p {margin-bottom:7px;line-height:1.4;}
  .stApp:has(.snap-landing-marker) .ai-actions {margin-bottom:5px;}
  .stApp:has(.snap-landing-marker) .ai-video-grid {padding:8px;gap:8px;}
  .stApp:has(.snap-landing-marker) .ai-question {margin-bottom:5px;padding:6px 9px;}
  .stApp:has(.snap-landing-marker) .ai-card-head {min-height:32px;}
  .stApp:has(.snap-landing-marker) .ai-card-footer {min-height:30px;}
}
/* Fresh split-hero composition */
.stApp:has(.snap-landing-marker) .header-nav {
  display:grid!important;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);
  height:68px!important;gap:22px!important;border-color:rgba(255,255,255,.08)!important;
}
.stApp:has(.snap-landing-marker) .ai-brand {grid-column:1;justify-self:start;}
.stApp:has(.snap-landing-marker) .ai-nav-links {
  grid-column:2;justify-content:center;gap:26px!important;
}
.stApp:has(.snap-landing-marker) .ai-top-cta {grid-column:3;justify-self:end;}
.stApp:has(.snap-landing-marker) .ai-hero {
  position:relative;isolation:isolate;display:grid!important;
  grid-template-columns:minmax(0,.88fr) minmax(0,1.12fr);
  align-items:center;justify-content:initial;gap:clamp(30px,5vw,72px);
  width:100%!important;max-width:1160px!important;height:calc(100vh - 68px);
  min-height:620px;box-sizing:border-box;margin:0 auto!important;padding:32px 24px;
}
.stApp:has(.snap-landing-marker) .ai-hero::before {
  position:absolute;top:7%;right:-15%;z-index:-1;width:75%;height:88%;
  border:1px solid rgba(255,255,255,.035);border-radius:48% 52% 40% 60%;
  background:radial-gradient(ellipse at 62% 42%,rgba(200,30,30,.14),transparent 67%);
  content:"";pointer-events:none;
}
.stApp:has(.snap-landing-marker) .ai-hero::after {
  position:absolute;right:10%;bottom:11%;z-index:-1;width:180px;height:180px;
  border:1px solid rgba(220,38,38,.12);border-radius:50%;
  box-shadow:0 0 0 22px rgba(220,38,38,.025),0 0 0 44px rgba(220,38,38,.018);
  content:"";pointer-events:none;
}
.stApp:has(.snap-landing-marker) .ai-copy {
  display:block;width:100%;max-width:490px;margin:0;text-align:left;
}
.stApp:has(.snap-landing-marker) .ai-badge {
  padding:8px 13px;border-color:rgba(248,113,113,.2);
  background:rgba(220,38,38,.09);color:#FCA5A5;font-size:.68rem;
}
.stApp:has(.snap-landing-marker) .ai-copy h1 {
  max-width:490px;margin:22px 0 16px;text-align:left;
  font-size:clamp(2.7rem,4.6vw,4rem);line-height:1.04;letter-spacing:-.055em;
}
.stApp:has(.snap-landing-marker) .ai-copy h1 span {
  background:linear-gradient(100deg,#FCA5A5 0%,#EF4444 55%,#B91C1C 100%);
  background-clip:text;-webkit-background-clip:text;color:transparent!important;
}
.stApp:has(.snap-landing-marker) .ai-copy p {
  max-width:470px;margin:0 0 23px;text-align:left;font-size:1rem;line-height:1.65;
}
.stApp:has(.snap-landing-marker) .ai-actions {justify-content:flex-start;margin:0 0 26px;}
.stApp:has(.snap-landing-marker) .ai-actions > .ai-btn-primary {
  min-height:46px;padding:10px 20px!important;border-radius:9px!important;font-size:.9rem;
  box-shadow:0 8px 26px rgba(220,38,38,.22);
}
.stApp:has(.snap-landing-marker) .ai-stats {
  display:grid;grid-template-columns:repeat(3,minmax(0,1fr));justify-content:stretch;
  width:100%;gap:12px;margin:0;padding:18px 0 0;border-top:1px solid rgba(255,255,255,.1);
}
.stApp:has(.snap-landing-marker) .ai-stat {
  display:grid;align-items:start;gap:4px;padding:0;border:0;
}
.stApp:has(.snap-landing-marker) .ai-stat strong {color:#F9FAFB;font-size:.96rem;}
.stApp:has(.snap-landing-marker) .ai-stat span {color:#9CA3AF;font-size:.7rem;white-space:normal;}
.stApp:has(.snap-landing-marker) .ai-preview {
  position:relative;width:100%;max-width:610px;justify-self:end;margin:0;padding:13px;
  border-color:rgba(255,255,255,.12);border-radius:20px;
  background:linear-gradient(145deg,rgba(255,255,255,.065),rgba(255,255,255,.018));
  box-shadow:0 30px 90px rgba(0,0,0,.45),0 0 50px rgba(200,30,30,.08);
}
.stApp:has(.snap-landing-marker) .ai-browser {
  border-color:rgba(255,255,255,.11);border-radius:14px;
  background:#111827;box-shadow:0 14px 38px rgba(0,0,0,.28);
}
.stApp:has(.snap-landing-marker) .ai-card-head {min-height:44px;padding:0 14px;}
.stApp:has(.snap-landing-marker) .ai-video-grid {gap:11px;padding:12px;}
.stApp:has(.snap-landing-marker) .ai-video-tile {
  aspect-ratio:16/10.5;border-color:rgba(255,255,255,.08);border-radius:10px;
  background:radial-gradient(ellipse at 50% 20%,#263248 0%,#111827 74%);
}
.stApp:has(.snap-landing-marker) .ai-video-candidate {
  background:radial-gradient(ellipse at 50% 20%,#475569 0%,#1F2937 76%);
}
.stApp:has(.snap-landing-marker) .ai-silhouette {height:88%;max-width:58%;}
.stApp:has(.snap-landing-marker) .ai-tile-label {
  bottom:8px;left:8px;padding:5px 8px;border-color:rgba(255,255,255,.11);
  border-radius:6px;background:rgba(11,15,25,.72);font-size:.59rem;
}
.stApp:has(.snap-landing-marker) .ai-question {
  margin:0 12px 10px;padding:11px 12px;border-color:rgba(255,255,255,.1);
  background:rgba(255,255,255,.035);
}
.stApp:has(.snap-landing-marker) .ai-question-text {font-size:.78rem;}
.stApp:has(.snap-landing-marker) .ai-card-footer {min-height:40px;padding:0 13px;}
@media (max-width:900px) {
  .stApp:has(.snap-landing-marker) .ai-hero {
    grid-template-columns:minmax(0,1fr);height:auto;min-height:0;gap:28px;padding:44px 24px;
  }
  .stApp:has(.snap-landing-marker) .ai-copy {max-width:680px;margin:0 auto;text-align:center;}
  .stApp:has(.snap-landing-marker) .ai-copy h1 {max-width:680px;margin:18px auto 12px;text-align:center;}
  .stApp:has(.snap-landing-marker) .ai-copy p {max-width:620px;margin:0 auto 18px;text-align:center;}
  .stApp:has(.snap-landing-marker) .ai-actions {justify-content:center;margin-bottom:18px;}
  .stApp:has(.snap-landing-marker) .ai-stats {max-width:560px;margin:0 auto;text-align:left;}
  .stApp:has(.snap-landing-marker) .ai-preview {justify-self:center;}
}
@media (max-width:640px) {
  .stApp:has(.snap-landing-marker) .header-nav {
    grid-template-columns:minmax(0,1fr) auto;height:62px!important;padding:0 16px;gap:10px!important;
  }
  .stApp:has(.snap-landing-marker) .ai-brand {font-size:.86rem;gap:8px;}
  .stApp:has(.snap-landing-marker) .ai-brand img {width:31px;height:31px;flex-basis:31px;}
  .stApp:has(.snap-landing-marker) .ai-top-cta {padding:8px 10px!important;font-size:.68rem;}
  .stApp:has(.snap-landing-marker) .ai-hero {gap:22px;padding:30px 16px;}
  .stApp:has(.snap-landing-marker) .ai-copy h1 {font-size:clamp(2.35rem,10vw,3.1rem);}
  .stApp:has(.snap-landing-marker) .ai-stats {gap:9px;}
  .stApp:has(.snap-landing-marker) .ai-stat span {font-size:.65rem;}
  .stApp:has(.snap-landing-marker) .ai-preview {padding:8px;border-radius:14px;}
  .stApp:has(.snap-landing-marker) .ai-video-grid {gap:7px;padding:8px;}
  .stApp:has(.snap-landing-marker) .ai-card-head {min-height:36px;padding:0 9px;}
  .stApp:has(.snap-landing-marker) .ai-card-title {font-size:.62rem;}
  .stApp:has(.snap-landing-marker) .ai-timer {padding:3px 5px;font-size:.56rem;}
  .stApp:has(.snap-landing-marker) .ai-question {margin:0 8px 7px;padding:8px;}
  .stApp:has(.snap-landing-marker) .ai-card-footer {gap:5px;min-height:32px;padding:0 8px;font-size:.53rem;}
  .stApp:has(.snap-landing-marker) .ai-score-pill {padding:4px 5px;font-size:.5rem;}
}
</style>
"""


PRO_LANDING_CSS = """
<style>
.stApp:has(.snap-landing-marker) {
  --pro-bg:#0B0F19;
  --pro-panel:#111827;
  --pro-panel-soft:rgba(255,255,255,.035);
  --pro-line:rgba(255,255,255,.09);
  --pro-white:#F9FAFB;
  --pro-copy:#A7B0BF;
  --pro-muted:#748094;
  --pro-red:#DC2626;
  --pro-red-soft:#F87171;
  background:var(--pro-bg)!important;
  color:var(--pro-white)!important;
  font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif!important;
}
.stApp:has(.snap-landing-marker) .block-container {
  width:100%!important;max-width:none!important;margin:0!important;padding:0!important;
  background:var(--pro-bg)!important;font-family:inherit!important;
}
.stApp:has(.snap-landing-marker) section.main {
  background:var(--pro-bg)!important;scroll-behavior:smooth;
}
.stApp:has(.snap-landing-marker) [data-testid="stHeader"],
.stApp:has(.snap-landing-marker) [data-testid="stToolbar"],
.stApp:has(.snap-landing-marker) [data-testid="stFooter"],
.stApp:has(.snap-landing-marker) #MainMenu,
.stApp:has(.snap-landing-marker) [data-testid="stHeaderActionElements"],
.stApp:has(.snap-landing-marker) a.anchor-link,
.stApp:has(.snap-landing-marker) a[data-testid="stMarkdownAnchor"],
.stApp:has(.snap-landing-marker) a[data-testid="stAnchor"] {display:none!important;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-2,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-4,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-5 {
  box-sizing:border-box;min-height:100vh;height:auto!important;overflow:visible!important;
  background:var(--pro-bg)!important;color:var(--pro-white)!important;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 {
  display:block!important;padding:0!important;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 > [data-testid="stVerticalBlock"] {
  min-height:100vh;gap:0!important;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 [data-testid="stMarkdownContainer"] {
  height:auto!important;min-height:0!important;margin:0!important;padding:0!important;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 .ai-slide-one {
  position:relative;isolation:isolate;min-height:100vh;overflow:hidden;background:var(--pro-bg)!important;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-1 .ai-slide-one:before {
  position:absolute;inset:0;z-index:-1;pointer-events:none;
  background:
    radial-gradient(ellipse at 74% 44%,rgba(200,30,30,.14),transparent 40%),
    radial-gradient(ellipse at 14% 94%,rgba(31,41,55,.34),transparent 38%);
  content:"";
}
.stApp:has(.snap-landing-marker) .header-nav {
  display:grid!important;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);
  align-items:center;gap:24px;width:100%;max-width:1160px;height:68px;
  box-sizing:border-box;margin:0 auto;padding:0 24px;
  border-bottom:1px solid var(--pro-line);white-space:nowrap;flex-wrap:nowrap;
}
.stApp:has(.snap-landing-marker) .ai-brand {
  display:flex;grid-column:1;align-items:center;justify-self:start;gap:10px;
  color:var(--pro-white)!important;font-size:.98rem;font-weight:700;letter-spacing:-.02em;
}
.stApp:has(.snap-landing-marker) .ai-brand img {
  display:block;width:34px;height:34px;flex:0 0 34px;border:1px solid rgba(220,38,38,.7);
  border-radius:50%;object-fit:cover;
}
.stApp:has(.snap-landing-marker) .ai-nav-links {
  display:flex;grid-column:2;align-items:center;justify-content:center;gap:28px;
  white-space:nowrap;flex-wrap:nowrap;
}
.stApp:has(.snap-landing-marker) .ai-nav-link,
.stApp:has(.snap-landing-marker) .ai-nav-link:link,
.stApp:has(.snap-landing-marker) .ai-nav-link:visited {
  color:#9CA3AF!important;text-decoration:none!important;font-size:.84rem;font-weight:500;
  transition:color .15s ease;
}
.stApp:has(.snap-landing-marker) .ai-nav-link:hover {color:#FFFFFF!important;}
.stApp:has(.snap-landing-marker) .ai-btn-primary,
.stApp:has(.snap-landing-marker) .ai-btn-primary:link,
.stApp:has(.snap-landing-marker) .ai-btn-primary:visited {
  display:inline-flex!important;min-height:40px;align-items:center;justify-content:center;
  box-sizing:border-box;padding:9px 16px!important;border:1px solid var(--pro-red)!important;
  border-radius:8px!important;background:var(--pro-red)!important;color:#FFFFFF!important;
  font-size:.84rem;font-weight:650;text-decoration:none!important;white-space:nowrap;
  box-shadow:0 7px 20px rgba(220,38,38,.18);transition:background .16s ease,box-shadow .16s ease;
}
.stApp:has(.snap-landing-marker) .ai-btn-primary:hover {
  border-color:#B91C1C!important;background:#B91C1C!important;
  box-shadow:0 9px 25px rgba(220,38,38,.28);
}
.stApp:has(.snap-landing-marker) .ai-top-cta {grid-column:3;justify-self:end;padding:9px 17px!important;}
.stApp:has(.snap-landing-marker) .ai-hero {
  position:relative;isolation:isolate;display:grid!important;
  grid-template-columns:minmax(0,.92fr) minmax(0,1.08fr);align-items:center;
  gap:clamp(34px,5.2vw,72px);width:100%!important;max-width:1160px!important;
  min-height:calc(100vh - 68px);box-sizing:border-box;margin:0 auto!important;
  padding:clamp(28px,5vh,48px) 24px;
}
.stApp:has(.snap-landing-marker) .ai-copy {
  display:block;width:100%;min-width:0;max-width:500px;margin:0;text-align:left;
}
.stApp:has(.snap-landing-marker) .ai-badge {
  display:inline-flex;align-items:center;gap:9px;padding:7px 11px;
  border:1px solid rgba(248,113,113,.18);border-radius:999px;
  background:rgba(220,38,38,.08);color:#FCA5A5;font-size:.66rem;
  font-weight:700;letter-spacing:.085em;white-space:nowrap;
}
.stApp:has(.snap-landing-marker) .ai-badge-dot {
  width:7px;height:7px;flex:0 0 7px;border-radius:50%;background:var(--pro-red);
  box-shadow:0 0 10px rgba(220,38,38,.55);
}
.stApp:has(.snap-landing-marker) .ai-copy h1 {
  max-width:500px;margin:20px 0 15px;color:var(--pro-white)!important;
  font-size:clamp(2.6rem,4.4vw,3.8rem);font-weight:750;line-height:1.04;
  letter-spacing:-.055em;text-align:left;
}
.stApp:has(.snap-landing-marker) .ai-copy h1 span {
  background:linear-gradient(100deg,#FCA5A5 0%,#EF4444 53%,#B91C1C 100%);
  background-clip:text;-webkit-background-clip:text;color:transparent!important;
}
.stApp:has(.snap-landing-marker) .ai-copy p {
  max-width:465px;margin:0 0 22px;color:var(--pro-copy)!important;
  font-size:.98rem;line-height:1.62;text-align:left;
}
.stApp:has(.snap-landing-marker) .ai-actions {display:flex;align-items:center;justify-content:flex-start;margin:0 0 25px;}
.stApp:has(.snap-landing-marker) .ai-actions>.ai-btn-primary {
  min-height:44px;padding:10px 19px!important;border-radius:9px!important;font-size:.88rem;
}
.stApp:has(.snap-landing-marker) .ai-stats {
  display:grid;grid-template-columns:repeat(3,minmax(0,1fr));align-items:start;
  width:100%;gap:12px;margin:0;padding:16px 0 0;border-top:1px solid var(--pro-line);
}
.stApp:has(.snap-landing-marker) .ai-stat {display:grid;gap:4px;min-width:0;padding:0;border:0;}
.stApp:has(.snap-landing-marker) .ai-stat strong {color:#F3F4F6;font-size:.92rem;font-weight:700;}
.stApp:has(.snap-landing-marker) .ai-stat span {color:#8792A3;font-size:.68rem;line-height:1.4;white-space:normal;}
.stApp:has(.snap-landing-marker) .ai-preview {
  position:relative;width:100%;min-width:0;max-width:620px;justify-self:end;box-sizing:border-box;
  margin:0;padding:13px;border:1px solid rgba(255,255,255,.11);border-radius:18px;
  background:linear-gradient(145deg,rgba(255,255,255,.065),rgba(255,255,255,.018));
  box-shadow:0 30px 80px rgba(0,0,0,.42),0 0 48px rgba(200,30,30,.07);
}
.stApp:has(.snap-landing-marker) .ai-browser {
  width:100%;overflow:hidden;border:1px solid rgba(255,255,255,.09);
  border-top:1px solid rgba(248,113,113,.38);border-radius:13px;
  background:#111827;box-shadow:0 14px 36px rgba(0,0,0,.26);
}
.stApp:has(.snap-landing-marker) .ai-card-head {
  display:grid;grid-template-columns:1fr auto 1fr;min-height:42px;
  align-items:center;padding:0 13px;border-bottom:1px solid rgba(255,255,255,.08);
}
.stApp:has(.snap-landing-marker) .ai-dots {display:flex;gap:5px;}
.stApp:has(.snap-landing-marker) .ai-dots i {width:7px;height:7px;border-radius:50%;background:#3C4657;}
.stApp:has(.snap-landing-marker) .ai-card-title {color:#E5E7EB;font-size:.72rem;font-weight:600;text-align:center;white-space:nowrap;}
.stApp:has(.snap-landing-marker) .ai-timer {
  justify-self:end;padding:4px 7px;border:1px solid rgba(220,38,38,.25);border-radius:999px;
  background:rgba(220,38,38,.09);color:#FCA5A5;font-size:.62rem;font-weight:650;white-space:nowrap;
}
.stApp:has(.snap-landing-marker) .ai-video-grid {display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:11px;}
.stApp:has(.snap-landing-marker) .ai-video-tile {
  position:relative;display:grid;min-width:0;height:auto;aspect-ratio:16/10;overflow:hidden;
  place-items:center;border:1px solid rgba(255,255,255,.07);border-radius:9px;
  background:radial-gradient(ellipse at 50% 20%,#263248 0%,#111827 75%);
}
.stApp:has(.snap-landing-marker) .ai-video-candidate {
  background:radial-gradient(ellipse at 50% 20%,#475569 0%,#1F2937 76%);
}
.stApp:has(.snap-landing-marker) .ai-silhouette {
  position:relative;z-index:1;display:block;width:auto;height:85%;max-width:56%;
  object-fit:contain;transform:none;
}
.stApp:has(.snap-landing-marker) .ai-tile-label {
  position:absolute;bottom:7px;left:7px;padding:4px 7px;border:1px solid rgba(255,255,255,.09);
  border-radius:5px;background:rgba(11,15,25,.75);color:#E5E7EB;font-size:.55rem;font-weight:600;
}
.stApp:has(.snap-landing-marker) .ai-video-candidate .ai-tile-label {color:#F3F4F6;}
.stApp:has(.snap-landing-marker) .ai-question {
  margin:0 11px 8px;padding:9px 11px;border:1px solid rgba(255,255,255,.09);
  border-radius:8px;background:rgba(255,255,255,.025);
}
.stApp:has(.snap-landing-marker) .ai-question-label {
  display:block;margin-bottom:4px;color:#F87171;font-size:.56rem;font-weight:700;letter-spacing:.08em;
}
.stApp:has(.snap-landing-marker) .ai-question-text {color:#D1D5DB;font-size:.72rem;line-height:1.45;}
.stApp:has(.snap-landing-marker) .ai-card-footer {
  display:flex;min-height:36px;align-items:center;gap:7px;padding:0 12px;
  border-top:1px solid rgba(255,255,255,.08);color:#9CA3AF;font-size:.6rem;
}
.stApp:has(.snap-landing-marker) .ai-green-dot {width:7px;height:7px;flex:0 0 7px;border-radius:50%;background:#34D399;}
.stApp:has(.snap-landing-marker) .ai-score-pill {
  margin-left:auto;padding:4px 7px;border:1px solid rgba(220,38,38,.23);
  border-radius:6px;background:rgba(220,38,38,.08);color:#FCA5A5;font-size:.59rem;font-weight:650;white-space:nowrap;
}
.stApp:has(.snap-landing-marker) .snap-section {
  width:100%;max-width:1160px;box-sizing:border-box;margin:0 auto;padding:72px 24px;
  scroll-margin-top:24px;
}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-2,
.stApp:has(.snap-landing-marker) .st-key-landing-slide-4 {background:#0D121E!important;}
.stApp:has(.snap-landing-marker) .snap-section-heading {max-width:690px;margin:0 auto 34px;text-align:center;}
.stApp:has(.snap-landing-marker) .snap-eyebrow,
.stApp:has(.snap-landing-marker) .snap-about-label {
  color:#F87171!important;font-size:.68rem;font-weight:700;letter-spacing:.09em;text-transform:uppercase;
}
.stApp:has(.snap-landing-marker) .snap-section-heading h2 {
  margin:10px auto;color:#F9FAFB!important;font-size:clamp(1.8rem,3vw,2.5rem);
  line-height:1.15;letter-spacing:-.04em;
}
.stApp:has(.snap-landing-marker) .snap-section-heading p {
  margin:0 auto;color:#9CA3AF!important;font-size:.94rem;line-height:1.65;
}
.stApp:has(.snap-landing-marker) .snap-timeline,
.stApp:has(.snap-landing-marker) .snap-feature-grid,
.stApp:has(.snap-landing-marker) .snap-example-grid {
  display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;
}
.stApp:has(.snap-landing-marker) .snap-tile,
.stApp:has(.snap-landing-marker) .snap-feature-card,
.stApp:has(.snap-landing-marker) .snap-example {
  min-width:0;padding:22px;border:1px solid var(--pro-line)!important;border-radius:13px;
  background:var(--pro-panel-soft)!important;box-shadow:0 12px 30px rgba(0,0,0,.16);
}
.stApp:has(.snap-landing-marker) .snap-tile h3,
.stApp:has(.snap-landing-marker) .snap-feature-card h3,
.stApp:has(.snap-landing-marker) .snap-example-title {color:#F3F4F6!important;}
.stApp:has(.snap-landing-marker) .snap-tile p,
.stApp:has(.snap-landing-marker) .snap-feature-card p,
.stApp:has(.snap-landing-marker) .snap-example-caption {color:#9CA3AF!important;line-height:1.65;}
.stApp:has(.snap-landing-marker) .snap-tile-icon,
.stApp:has(.snap-landing-marker) .snap-feature-icon {
  border:1px solid rgba(220,38,38,.14);border-radius:9px;background:rgba(220,38,38,.09)!important;color:#F87171!important;
}
.stApp:has(.snap-landing-marker) .snap-example-frame {border-color:var(--pro-line);border-radius:9px;}
.stApp:has(.snap-landing-marker) .st-key-landing-slide-3 #slide-3 {
  display:block!important;width:100%;max-width:1160px;box-sizing:border-box;
  margin:42px auto 0;padding:46px 24px 0;border-top:1px solid var(--pro-line);
}
.stApp:has(.snap-landing-marker) .snap-dark-grid {display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:44px;}
.stApp:has(.snap-landing-marker) .snap-dark-copy h2 {color:#F9FAFB!important;}
.stApp:has(.snap-landing-marker) .snap-dark-copy p,
.stApp:has(.snap-landing-marker) .snap-dark-list {color:#A7B0BF!important;}
.stApp:has(.snap-landing-marker) .snap-check {background:rgba(220,38,38,.1);color:#F87171;}
.stApp:has(.snap-landing-marker) .snap-scorecard,
.stApp:has(.snap-landing-marker) .snap-dark-card,
.stApp:has(.snap-landing-marker) .snap-about-card {
  border:1px solid var(--pro-line)!important;border-radius:14px;
  background:linear-gradient(150deg,rgba(255,255,255,.055),rgba(255,255,255,.02))!important;
  box-shadow:0 18px 48px rgba(0,0,0,.24);
}
.stApp:has(.snap-landing-marker) .snap-score-head,
.stApp:has(.snap-landing-marker) .snap-score-sub strong,
.stApp:has(.snap-landing-marker) .snap-score-bar strong {color:#F3F4F6!important;}
.stApp:has(.snap-landing-marker) .snap-score-head span:last-child,
.stApp:has(.snap-landing-marker) .snap-score-sub,
.stApp:has(.snap-landing-marker) .snap-score-bar {color:#9CA3AF!important;}
.stApp:has(.snap-landing-marker) .snap-score-feedback {
  border-color:var(--pro-line);border-radius:8px;background:rgba(255,255,255,.035);color:#CBD5E1;
}
.stApp:has(.snap-landing-marker) .snap-score-next {
  border-color:var(--pro-red);border-radius:7px;background:rgba(220,38,38,.08);color:#CBD5E1;
}
.stApp:has(.snap-landing-marker) .snap-score-next strong {color:#F9FAFB;}
.stApp:has(.snap-landing-marker) .snap-about-card {max-width:680px;margin:0 auto;padding:38px 32px;text-align:center;}
.stApp:has(.snap-landing-marker) .snap-about-card h2 {color:#F9FAFB!important;}
.stApp:has(.snap-landing-marker) .snap-about-card p,
.stApp:has(.snap-landing-marker) .snap-about-note {color:#A7B0BF!important;line-height:1.7;}
.stApp:has(.snap-landing-marker) .snap-about-divider {background:var(--pro-line);}
.stApp:has(.snap-landing-marker) .snap-footer {
  max-width:1160px;margin:0 auto;padding:20px 24px;border-top:1px solid var(--pro-line);
  color:#748094;font-size:.78rem;text-align:center;
}
.stApp:has(.snap-landing-marker) .snap-dots {right:20px;gap:10px;}
.stApp:has(.snap-landing-marker) .snap-dots a {
  width:7px;height:7px;border-color:#4B5563;background:#111827;
}
.stApp:has(.snap-landing-marker) .snap-dots a[aria-current="true"],
.stApp:has(.snap-landing-marker) .snap-dots a:hover {border-color:#DC2626;background:#DC2626;}
@media (max-width:980px) {
  .stApp:has(.snap-landing-marker) .header-nav {gap:16px;}
  .stApp:has(.snap-landing-marker) .ai-nav-links {gap:18px;}
  .stApp:has(.snap-landing-marker) .ai-hero {gap:30px;}
}
@media (max-width:860px) {
  .stApp:has(.snap-landing-marker) .header-nav {grid-template-columns:1fr auto;}
  .stApp:has(.snap-landing-marker) .ai-nav-links {display:none;}
  .stApp:has(.snap-landing-marker) .ai-top-cta {grid-column:2;}
  .stApp:has(.snap-landing-marker) .ai-hero {
    grid-template-columns:minmax(0,1fr);height:auto;min-height:0;gap:30px;padding:42px 24px;
  }
  .stApp:has(.snap-landing-marker) .ai-copy {max-width:680px;margin:0 auto;text-align:center;}
  .stApp:has(.snap-landing-marker) .ai-copy h1 {max-width:680px;margin:18px auto 12px;text-align:center;}
  .stApp:has(.snap-landing-marker) .ai-copy p {max-width:620px;margin:0 auto 18px;text-align:center;}
  .stApp:has(.snap-landing-marker) .ai-actions {justify-content:center;margin-bottom:18px;}
  .stApp:has(.snap-landing-marker) .ai-stats {max-width:560px;margin:0 auto;text-align:left;}
  .stApp:has(.snap-landing-marker) .ai-preview {justify-self:center;}
  .stApp:has(.snap-landing-marker) .snap-timeline,
  .stApp:has(.snap-landing-marker) .snap-feature-grid,
  .stApp:has(.snap-landing-marker) .snap-example-grid {grid-template-columns:repeat(2,minmax(0,1fr));}
}
@media (max-width:600px) {
  .stApp:has(.snap-landing-marker) .header-nav {height:62px;padding:0 14px;gap:10px;}
  .stApp:has(.snap-landing-marker) .ai-brand {gap:8px;font-size:.84rem;}
  .stApp:has(.snap-landing-marker) .ai-brand img {width:30px;height:30px;flex-basis:30px;}
  .stApp:has(.snap-landing-marker) .ai-top-cta {min-height:36px;padding:7px 9px!important;font-size:.66rem;}
  .stApp:has(.snap-landing-marker) .ai-hero {gap:22px;padding:30px 16px;}
  .stApp:has(.snap-landing-marker) .ai-copy h1 {font-size:clamp(2.25rem,10vw,3.1rem);}
  .stApp:has(.snap-landing-marker) .ai-copy p {font-size:.92rem;line-height:1.55;}
  .stApp:has(.snap-landing-marker) .ai-stats {gap:8px;}
  .stApp:has(.snap-landing-marker) .ai-stat span {font-size:.64rem;}
  .stApp:has(.snap-landing-marker) .ai-preview {padding:8px;border-radius:13px;}
  .stApp:has(.snap-landing-marker) .ai-video-grid {gap:7px;padding:8px;}
  .stApp:has(.snap-landing-marker) .ai-card-head {min-height:36px;padding:0 9px;}
  .stApp:has(.snap-landing-marker) .ai-card-title {font-size:.6rem;}
  .stApp:has(.snap-landing-marker) .ai-timer {padding:3px 5px;font-size:.54rem;}
  .stApp:has(.snap-landing-marker) .ai-tile-label {bottom:4px;left:4px;padding:3px 4px;font-size:.47rem;}
  .stApp:has(.snap-landing-marker) .ai-question {margin:0 8px 7px;padding:8px;}
  .stApp:has(.snap-landing-marker) .ai-question-text {font-size:.66rem;}
  .stApp:has(.snap-landing-marker) .ai-card-footer {gap:5px;min-height:31px;padding:0 8px;font-size:.51rem;}
  .stApp:has(.snap-landing-marker) .ai-score-pill {padding:4px 5px;font-size:.48rem;}
  .stApp:has(.snap-landing-marker) .snap-section {padding:48px 16px;}
  .stApp:has(.snap-landing-marker) .snap-timeline,
  .stApp:has(.snap-landing-marker) .snap-feature-grid,
  .stApp:has(.snap-landing-marker) .snap-example-grid,
  .stApp:has(.snap-landing-marker) .snap-dark-grid {grid-template-columns:1fr;}
  .stApp:has(.snap-landing-marker) .snap-example {display:block;}
  .stApp:has(.snap-landing-marker) .snap-example-frame {grid-row:auto;}
  .stApp:has(.snap-landing-marker) .snap-about-card {padding:28px 20px;}
  .stApp:has(.snap-landing-marker) .st-key-landing-slide-3 #slide-3 {margin-top:32px;padding:34px 0 0;}
}
@media (max-height:820px) and (min-width:861px) {
  .stApp:has(.snap-landing-marker) .ai-hero {gap:24px;padding-top:22px;padding-bottom:22px;}
  .stApp:has(.snap-landing-marker) .ai-copy h1 {margin:16px 0 12px;font-size:clamp(2.45rem,4vw,3.35rem);}
  .stApp:has(.snap-landing-marker) .ai-copy p {margin-bottom:16px;line-height:1.5;}
  .stApp:has(.snap-landing-marker) .ai-actions {margin-bottom:18px;}
  .stApp:has(.snap-landing-marker) .ai-video-grid {padding:9px;gap:8px;}
  .stApp:has(.snap-landing-marker) .ai-card-head {min-height:36px;}
  .stApp:has(.snap-landing-marker) .ai-question {margin-bottom:6px;padding:7px 9px;}
  .stApp:has(.snap-landing-marker) .ai-card-footer {min-height:32px;}
}
</style>
"""


def render_landing_page() -> None:
  st.markdown(SNAP_CSS, unsafe_allow_html=True)
  st.markdown('<div class="snap-landing-marker" aria-hidden="true"></div><nav class="snap-dots" aria-label="Slide navigation"><a href="#slide-1" aria-label="Slide 1" aria-current="true"></a><a href="#slide-2" aria-label="Slide 2"></a><a href="#slide-3" aria-label="Slide 3"></a><a href="#slide-4" aria-label="Slide 4"></a><a href="#slide-5" aria-label="Slide 5"></a></nav>', unsafe_allow_html=True)

  with st.container(key="landing-slide-1"):
    st.markdown(
      f'''<style>
.block-container {{max-width:100% !important; padding:0 !important;}}
.ai-btn-primary, .ai-btn-primary:link, .ai-btn-primary:visited, .ai-btn-primary:hover {{background:#C81E1E !important; color:#FFFFFF !important; text-decoration:none !important; padding:12px 24px !important; border-radius:10px !important; font-weight:600 !important; display:inline-flex !important; align-items:center !important; border:none !important;}}
.ai-btn-outline, .ai-btn-outline:link, .ai-btn-outline:visited {{background:#FFFFFF !important; color:#111827 !important; text-decoration:none !important; padding:12px 24px !important; border-radius:10px !important; font-weight:600 !important; border:1px solid #E5E7EB !important; display:inline-flex !important; align-items:center !important;}}
.ai-nav-link, .ai-nav-link:link, .ai-nav-link:visited {{color:#374151 !important; text-decoration:none !important; font-weight:500 !important;}}
.ai-slide-one {{width:100%; min-height:100vh; box-sizing:border-box; background:#fff;}}
.header-nav {{display:flex; align-items:center; justify-content:space-between; max-width:1200px; width:100%; height:64px; box-sizing:border-box; margin:0 auto; padding:10px 2rem; border-bottom:1px solid #F3F4F6; gap:1.5rem; white-space:nowrap; flex-wrap:nowrap;}}
.ai-brand {{display:flex; align-items:center; gap:10px; white-space:nowrap; color:#111827; font-weight:750; font-size:1rem; flex:0 0 auto;}}
.ai-brand img {{display:block; width:34px; height:34px; flex:0 0 34px; border:2px solid #C81E1E; border-radius:50%; object-fit:cover;}}
.ai-nav-links {{display:flex; flex:1 1 auto; align-items:center; justify-content:center; gap:2rem; flex-wrap:nowrap; white-space:nowrap;}}
.ai-top-cta.ai-btn-primary {{flex:0 0 auto; padding:.6rem 1.25rem !important; border-radius:10px !important; white-space:nowrap;}}
.ai-hero {{display:grid; grid-template-columns:1.05fr 0.95fr; align-items:center; gap:3rem; width:100% !important; max-width:1200px !important; min-height:auto; margin:0 auto !important; padding:20px 2rem; box-sizing:border-box;}}
.ai-copy {{flex:1 1 50%; min-width:0; max-width:560px;}}
.ai-badge {{display:inline-flex; align-items:center; gap:8px; padding:8px 12px; border:1px solid #F2D5D5; border-radius:999px; background:#FDF2F2; color:#9B1C1C; font-size:.68rem; font-weight:700; letter-spacing:.08em; white-space:nowrap;}}
.ai-badge-dot {{width:7px; height:7px; flex:0 0 7px; border-radius:50%; background:#C81E1E;}}
.ai-copy h1 {{margin:8px 0 10px; color:#111827; font-size:clamp(2.1rem,3.1vw,2.9rem); font-weight:800; line-height:1.08; letter-spacing:-.02em; word-break:normal; overflow-wrap:normal; white-space:normal;}}
.ai-copy h1 span {{color:#C81E1E;}}
.ai-copy p {{max-width:520px; margin:0 0 12px; color:#4B5563; font-size:.98rem; line-height:1.45;}}
.ai-actions {{display:flex; flex-wrap:wrap; align-items:center; gap:14px; margin:0 0 14px;}}
.ai-stats {{display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); align-items:start; gap:12px; margin-top:2px; padding-top:12px; border-top:1px solid #E5E7EB;}}
.ai-stat {{display:grid; gap:3px;}}
.ai-stat strong {{color:#111827; font-size:.88rem; font-weight:750;}}
.ai-stat span {{color:#6B7280; font-size:.68rem;}}
.ai-preview {{box-sizing:border-box; width:100%; min-width:0; max-width:540px; justify-self:end; padding:14px; border:1px solid #F2D5D5; border-radius:18px; background:#FFF5F5;}}
.ai-browser {{box-sizing:border-box; width:100%; padding:0; overflow:hidden; border:1px solid #E5E7EB; border-radius:16px; background:#FFFFFF; box-shadow:0 24px 50px rgba(17,24,39,.10);}}
.ai-card-head {{display:grid; grid-template-columns:1fr auto 1fr; min-height:48px; align-items:center; padding:0 14px; border-bottom:1px solid #E5E7EB;}}
.ai-dots {{display:flex; gap:5px;}}
.ai-dots i {{width:8px; height:8px; border-radius:50%; background:#E5E7EB;}}
.ai-card-title {{color:#374151; font-size:.75rem; font-weight:650; text-align:center; white-space:nowrap;}}
.ai-timer {{justify-self:end; padding:5px 8px; border:1px solid #F2D5D5; border-radius:999px; background:#FDF2F2; color:#9B1C1C; font-size:.66rem; font-weight:700; white-space:nowrap;}}
.ai-video-grid {{display:grid; grid-template-columns:1fr 1fr; gap:10px; padding:12px;}}
.ai-video-tile {{position:relative; display:grid; height:115px; min-width:0; overflow:hidden; place-items:center; border-radius:9px;}}
.ai-video-agent {{background:#1A202C;}}
.ai-video-candidate {{background:#DCE3EB;}}
.ai-silhouette {{display:block; width:66px; height:77px; max-width:70%; position:relative; z-index:1; transform:translateY(-5px);}}
.ai-tile-label {{position:absolute; bottom:8px; left:8px; padding:4px 7px; border-radius:5px; background:rgba(17,24,39,.72); color:#fff; font-size:.58rem; font-weight:600;}}
.ai-video-candidate .ai-tile-label {{background:rgba(255,255,255,.82); color:#374151;}}
.ai-question {{margin:0 10px 6px; padding:8px 10px; border:1px solid #E5E7EB; border-radius:8px; background:#fff;}}
.ai-question-label {{display:block; margin-bottom:4px; color:#C81E1E; font-size:.59rem; font-weight:750; letter-spacing:.08em; white-space:nowrap;}}
.ai-question-text {{color:#374151; font-size:.76rem; line-height:1.45;}}
.ai-card-footer {{display:flex; align-items:center; gap:7px; min-height:36px; padding:0 10px; border-top:1px solid #F3F4F6; color:#6B7280; font-size:.62rem;}}
.ai-green-dot {{width:7px; height:7px; flex:0 0 7px; border-radius:50%; background:#22A06B;}}
.ai-score-pill {{margin-left:auto; padding:5px 8px; border:1px solid #F2D5D5; border-radius:6px; background:#FDF2F2; color:#C81E1E; font-size:.63rem; font-weight:650; white-space:nowrap;}}
.ai-actions {{justify-content:flex-start; margin:0 0 12px;}}
.ai-actions > .ai-btn-outline {{display:none !important;}}
.ai-copy p {{margin-bottom:12px;}}
.ai-actions > .ai-btn-primary {{align-self:flex-start;}}
@media (max-width:1100px) {{.ai-hero {{gap:2rem; padding:18px 2rem;}} .ai-copy h1 {{font-size:clamp(2rem,3.1vw,2.7rem);}}}}
@media (max-width:980px) {{.ai-hero {{grid-template-columns:1fr; justify-items:stretch; gap:2rem;}} .ai-copy {{width:100%; max-width:none;}} .ai-preview {{width:100%; max-width:540px; justify-self:end;}}}}
@media (max-width:800px) {{.ai-nav-links {{display:none;}}}}
@media (max-width:640px) {{.header-nav {{height:60px; padding:8px 2rem; gap:10px;}} .ai-brand {{font-size:.82rem; gap:7px;}} .ai-brand img {{width:30px; height:30px; flex-basis:30px;}} .ai-hero {{min-height:0; padding:20px 2rem 28px; gap:20px;}} .ai-copy h1 {{font-size:2rem; margin:10px 0;}} .ai-copy p {{font-size:.9rem; margin:0 0 14px;}} .ai-actions {{gap:8px; margin:0 0 12px;}} .ai-stats {{gap:8px; padding-top:10px;}} .ai-btn-primary,.ai-btn-outline {{padding:10px 12px !important; font-size:.72rem;}} .ai-preview {{padding:10px; border-radius:15px;}} .ai-video-tile {{height:105px;}} .ai-card-title {{font-size:.68rem;}}}}
#slide-1 .header-nav {{display:flex!important; align-items:center!important; justify-content:center!important; width:fit-content!important; max-width:calc(100% - 32px)!important; height:auto!important; min-height:60px; margin:14px auto 0!important; padding:10px 20px!important; border:1px solid rgba(255,255,255,.1)!important; border-radius:16px; background:rgba(255,255,255,.035); text-align:center!important;}}
#slide-1 .ai-brand {{display:flex; align-items:center; justify-content:center; margin:0 auto; text-align:center;}}
#slide-1 .ai-brand > .ai-brand-name {{display:flex; align-items:center; gap:.45em; line-height:1; font-size:1.12rem; font-weight:700; letter-spacing:-.035em;}}
#slide-1 .ai-brand-accent {{padding:.32em .48em; border:1px solid rgba(248,113,113,.24); border-radius:6px; background:rgba(220,38,38,.14); color:#FCA5A5; font-size:.62em; font-weight:800; letter-spacing:.08em; text-transform:uppercase;}}
#slide-1 .ai-brand-title {{color:#F9FAFB; font-weight:700; letter-spacing:-.025em;}}
</style>
<section id="slide-1" class="ai-slide-one"><header class="header-nav"><div class="ai-brand">{LOGO_IMG}<span class="ai-brand-name"><span class="ai-brand-accent">AI</span><span class="ai-brand-title">Interviewer</span></span></div></header><main class="ai-hero"><section class="ai-copy"><span class="ai-badge"><i class="ai-badge-dot"></i>AI-POWERED MOCK INTERVIEWS</span><h1>Your Next Opportunity Starts With <span>One Interview.</span></h1><p>Personalized, resume-aware practice by video or text, with clear feedback to help you prepare for your next opportunity.</p><div class="ai-actions"><a class="ai-btn-primary" href="?route=dashboard">Start Your Interview &rarr;</a></div><div class="ai-stats"><div class="ai-stat"><strong>5 min</strong><span>Focused sessions</span></div><div class="ai-stat"><strong>PDF</strong><span>Resume-aware</span></div><div class="ai-stat"><strong>100%</strong><span>Actionable scorecards</span></div></div></section><section class="ai-preview"><div class="ai-browser"><div class="ai-card-head"><span class="ai-dots"><i></i><i></i><i></i></span><span class="ai-card-title">AI Interview Session</span><span class="ai-timer">04:32</span></div><div class="ai-video-grid"><div class="ai-video-tile ai-video-agent"><svg class="ai-silhouette" viewBox="0 0 120 140" aria-hidden="true"><circle cx="60" cy="42" r="23" fill="#E8C6B9"/><path d="M15 137c2-31 18-51 45-51s43 20 45 51H15Z" fill="#465064"/><path d="M40 43c2-16 10-25 20-25 13 0 21 9 22 25-7-7-15-10-22-10s-14 3-20 10Z" fill="#111827"/></svg><span class="ai-tile-label">AI Interviewer</span></div><div class="ai-video-tile ai-video-candidate"><svg class="ai-silhouette" viewBox="0 0 120 140" aria-hidden="true"><circle cx="60" cy="42" r="23" fill="#D5AA92"/><path d="M15 137c2-31 18-51 45-51s43 20 45 51H15Z" fill="#64748B"/><path d="M37 42c0-17 10-27 23-27 15 0 23 10 23 27-6-8-14-12-23-12s-17 4-23 12Z" fill="#3F342F"/></svg><span class="ai-tile-label">Candidate</span></div></div><div class="ai-question"><span class="ai-question-label">QUESTION 2 OF 3</span><div class="ai-question-text">Tell me about a challenging project you&apos;ve worked on.</div></div><div class="ai-card-footer"><i class="ai-green-dot"></i><span>Interview in progress</span><span class="ai-score-pill">Overall Score: 85/100</span></div></div></section></main></section>''',
      unsafe_allow_html=True,
    )

  st.markdown(PRO_LANDING_CSS, unsafe_allow_html=True)

  with st.container(key="landing-slide-2"):
    st.markdown(
      '''<section id="slide-2" class="snap-section"><div class="snap-section-heading"><span class="snap-eyebrow">A focused practice loop</span><h2>From resume to scorecard in 3 focused steps</h2><p>A clear path from your experience to practical interview preparation.</p></div><div class="snap-timeline"><article class="snap-tile"><span class="snap-tile-number">01</span><span class="snap-tile-icon"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M6 4h12v16H6zM9 8h6M9 12h6M9 16h4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></span><h3>Set role &amp; upload PDF</h3><p>Questions adapt directly to your projects and target role.</p></article><article class="snap-tile"><span class="snap-tile-number">02</span><span class="snap-tile-icon"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="6" width="13" height="12" rx="2" stroke="currentColor" stroke-width="1.7"/><path d="m16 10 5-3v10l-5-3M8 3v3m3-3v3" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></span><h3>5-minute live session</h3><p>Practice by voice, video, or text with smart follow-ups.</p></article><article class="snap-tile"><span class="snap-tile-number">03</span><span class="snap-tile-icon"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 19V5m0 14h15M9 15l3-4 3 2 4-6" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></span><h3>Actionable scorecard</h3><p>Review per-answer feedback, skill gaps, and one next project.</p></article></div></section>''',
      unsafe_allow_html=True,
    )

  with st.container(key="landing-slide-3"):
    st.markdown(
      '''<section id="slide-3" class="snap-section"><div class="snap-section-heading"><span class="snap-eyebrow">Product preview</span><h2>Three views that sharpen every answer</h2><p>From resume context to a more confident next attempt.</p></div><div class="snap-example-grid"><article class="snap-example"><div class="snap-example-frame snap-resume-bg"><div class="snap-resume-paper"><div class="snap-resume-top"><span>Resume.pdf</span><span>PDF</span></div><div class="snap-resume-lines"><i></i><i></i><i></i></div><div class="snap-skill-chips"><span>Java</span><span>Spring Boot</span><span>SQL</span><span>REST APIs</span></div></div></div><h3 class="snap-example-title">Resume Skill Scan</h3><p class="snap-example-caption">Relevant experience organized into interview-ready context.</p></article><article class="snap-example"><div class="snap-example-frame snap-live-bg"><div class="snap-live-top"><span class="snap-live-pill">LIVE · 04:12</span><span>Mock interview</span></div><div class="snap-live-content"><div class="snap-avatar"></div><div class="snap-live-right"><div class="snap-wave"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="snap-question">Walk me through how you handled caching in your recent project.</div></div></div></div><h3 class="snap-example-title">Live Video &amp; Text Session</h3><p class="snap-example-caption">Focused questions with natural, one-at-a-time follow-ups.</p></article><article class="snap-example"><div class="snap-example-frame snap-report-bg"><div class="snap-report"><div class="snap-report-head"><span>Interview summary</span><span>Backend role</span></div><div class="snap-report-score">82/100 <small>Overall score</small></div><div class="example-micro-label">SKILL GAPS</div><div class="snap-skill-chips"><span>System Design</span><span>Redis</span></div><div class="snap-report-next"><strong>Recommended Next Project</strong>Build and benchmark a cache-backed API.</div></div></div><h3 class="snap-example-title">Skill Gap Radar</h3><p class="snap-example-caption">Turn missing skills into a focused project recommendation.</p></article></div></section>''',
      unsafe_allow_html=True,
    )

  with st.container(key="landing-slide-4"):
    st.markdown(
      '''<section id="slide-4" class="snap-section"><div class="snap-dark-grid"><div class="snap-dark-copy"><span class="snap-eyebrow">Your next step, made clear</span><h2>Walk away knowing exactly what to fix</h2><p>Turn each practice session into a practical plan. See what worked, identify the gaps, and focus your effort where it matters.</p><div class="snap-dark-list"><span><i class="snap-check">✓</i>Per-answer scoring &amp; critique</span><span><i class="snap-check">✓</i>Exact resume skill gaps</span><span><i class="snap-check">✓</i>One portfolio project to build next</span></div></div><div class="snap-scorecard snap-dark-card"><div class="snap-score-head"><span>Interview scorecard</span><span>Role-calibrated review</span></div><div class="snap-score-body"><div class="snap-score-overall"><span class="snap-score-number">82</span><span class="snap-score-sub"><strong>Overall score / 100</strong>Backend Developer interview</span></div><div class="snap-score-bars"><div class="snap-score-bar"><strong><span>Technical</span><span>8/10</span></strong><div class="snap-score-track"><div class="snap-score-fill" style="width:80%"></div></div></div><div class="snap-score-bar"><strong><span>Communication</span><span>9/10</span></strong><div class="snap-score-track"><div class="snap-score-fill" style="width:90%"></div></div></div><div class="snap-score-bar"><strong><span>Role fit</span><span>7/10</span></strong><div class="snap-score-track"><div class="snap-score-fill" style="width:70%"></div></div></div></div><div class="snap-score-feedback">Your explanation was clear and well structured. Add a concrete example to make the impact easier to assess.</div><div class="snap-score-next"><strong>Recommended next</strong>Build a cache-backed service with metrics and load tests.</div></div></div></section>''',
      unsafe_allow_html=True,
    )

  with st.container(key="landing-slide-5"):
    st.markdown(
      f'''<section id="slide-5" class="snap-section"><div class="snap-about-card">{LOGO_IMG}<span class="snap-about-label">ABOUT THE CREATOR</span><h2>Created by Sharukesh M</h2><p>Final-year engineering student and aspiring software engineer building practical AI-powered tools to make technical interview prep focused, realistic, and accessible.</p><div class="snap-about-divider"></div><span class="snap-about-note">Scroll back up to launch the dashboard anytime.</span></div></section><footer class="snap-footer">© 2026 AI Interviewer · Designed &amp; built by Sharukesh M</footer>''',
      unsafe_allow_html=True,
    )

  components.html(
    """
    <script>
    (() => {
      const parentWindow = window.parent;
      const doc = parentWindow.document;
      const slides = ["slide-1", "slide-2", "slide-3", "slide-4", "slide-5"];
      const apiKey = "__aiInterviewerSlidePagination";
      if (parentWindow[apiKey]) {
        parentWindow[apiKey].refresh();
        return;
      }

      let observer;
      const activeTargets = new Set();
      const getDots = () => Array.from(doc.querySelectorAll(".snap-dots a[href^='#slide-']"));
      const setActive = (slideId) => {
        if (!slides.includes(slideId)) return;
        getDots().forEach((dot) => {
          const active = dot.getAttribute("href") === `#${slideId}`;
          dot.classList.toggle("active", active);
          if (active) dot.setAttribute("aria-current", "true");
          else dot.removeAttribute("aria-current");
        });
      };
      const syncFromViewport = () => {
        const viewportCenter = parentWindow.innerHeight / 2;
        let currentId = null;
        let nearestDistance = Infinity;
        slides.forEach((slideId) => {
          const section = doc.getElementById(slideId);
          if (!section) return;
          const rect = section.getBoundingClientRect();
          const distance = Math.abs((rect.top + rect.bottom) / 2 - viewportCenter);
          if (distance < nearestDistance) {
            nearestDistance = distance;
            currentId = slideId;
          }
        });
        if (currentId) setActive(currentId);
      };
      const refresh = () => {
        if (!observer) return;
        slides.forEach((slideId) => {
          const section = doc.getElementById(slideId);
          if (section && !activeTargets.has(section)) {
            activeTargets.add(section);
            observer.observe(section);
          }
        });
        const hashSlide = parentWindow.location.hash.slice(1);
        if (slides.includes(hashSlide)) setActive(hashSlide);
        else syncFromViewport();
      };

      observer = new parentWindow.IntersectionObserver(
        () => syncFromViewport(),
        { root: null, rootMargin: "-120px 0px -120px 0px", threshold: [0, 0.1, 0.25, 0.5, 1] }
      );
      parentWindow[apiKey] = { refresh };
      parentWindow.addEventListener("hashchange", () => {
        const slideId = parentWindow.location.hash.slice(1);
        if (slides.includes(slideId)) setActive(slideId);
        else syncFromViewport();
      });
      doc.addEventListener("click", (event) => {
        const dot = event.target.closest ? event.target.closest(".snap-dots a[href^='#slide-']") : null;
        if (dot) setActive(dot.getAttribute("href").slice(1));
      });
      new parentWindow.MutationObserver(refresh).observe(doc.body, { childList: true, subtree: true });
      refresh();
      parentWindow.requestAnimationFrame(syncFromViewport);
    })();
    </script>
    """,
    height=0,
  )


def _render_legacy_landing_page() -> None:
    st.markdown(LANDING_CSS, unsafe_allow_html=True)
    st.markdown('<div class="landing-shell">', unsafe_allow_html=True)

    with st.container(key="landing-header"):
        brand_col, nav_col = st.columns([1, 1.5], vertical_alignment="center")
        with brand_col:
            st.markdown(
                f'<div class="brand">{LOGO_SVG}<span>AI Interviewer</span></div>',
                unsafe_allow_html=True,
            )
        with nav_col:
            st.markdown(
                '<nav class="landing-links" aria-label="Main navigation"><a href="#how-it-works">How it works</a><a href="#examples">Examples</a><a href="#scorecard">Scorecard</a></nav>',
                unsafe_allow_html=True,
            )

    with st.container(key="landing-hero"):
        st.markdown(
            '<section class="hero-copy"><span class="eyebrow">Resume-Aware Mock Interviews</span><h1>Practice realistic 5-minute interviews. Get actionable feedback.</h1><p>Choose a role, upload your resume, and practice by text or video. Leave with targeted feedback and a clear next step.</p></section>',
            unsafe_allow_html=True,
        )
        with st.container(key="landing-hero-cta"):
            st.markdown('<a class="text-link" href="#how-it-works">See how it works&nbsp; &darr;</a>', unsafe_allow_html=True)
        st.markdown(
            '''<div class="hero-preview"><div class="preview-window"><div class="preview-top"><span class="preview-title">Interview scorecard</span><span class="preview-status">Interview complete</span></div><div class="preview-body"><div class="preview-scoreline"><span class="preview-score">82</span><span class="preview-scoremeta"><strong>Overall score</strong>Backend Developer · Practice session</span></div><div class="skill-bars"><div class="skill-bar"><strong><span>Technical</span><span>8/10</span></strong><div class="bar-track"><div class="bar-fill" style="width:80%"></div></div></div><div class="skill-bar"><strong><span>Communication</span><span>9/10</span></strong><div class="bar-track"><div class="bar-fill" style="width:90%"></div></div></div><div class="skill-bar"><strong><span>Role fit</span><span>7/10</span></strong><div class="bar-track"><div class="bar-fill" style="width:70%"></div></div></div></div><div class="feedback-box"><span class="feedback-label">Answer feedback</span><p>Clear explanation of the trade-offs. Add a concrete example of how you measured the improvement.</p></div><div class="project-pill"><strong>Recommended next:</strong> Build a production-ready caching layer</div></div></div></div>''',
            unsafe_allow_html=True,
        )

    st.markdown(
        '''<div id="how-it-works" class="steps-band"><section class="section"><div class="section-heading"><h2>A focused practice loop</h2><p>From your resume to a clear next step, each session is designed to make practice useful.</p></div><div class="step-grid"><article class="step-card"><span class="step-num">STEP 01</span><h3>Set role &amp; upload resume</h3><p>Enter your target job role and upload a PDF resume so questions can draw on your projects and experience.</p></article><article class="step-card"><span class="step-num">STEP 02</span><h3>Take a 5-minute interview</h3><p>Choose a video or text session with focused questions and realistic follow-ups, one at a time.</p></article><article class="step-card"><span class="step-num">STEP 03</span><h3>Review your scorecard</h3><p>Review your performance, identify skills to strengthen, and leave with a concrete project direction.</p></article></div></section></div>''',
        unsafe_allow_html=True,
    )

    st.markdown(
      '''<div id="examples" class="examples-band"><section class="section examples-section"><div class="section-heading"><h2>See it in action</h2><p>A closer look at the moments that turn interview practice into a clear next step.</p></div><div class="example-grid"><article class="example-card"><div class="example-frame resume-frame"><div class="resume-sheet"><div class="resume-head"><span>Resume.pdf</span><span class="resume-pdf-tag">PDF</span></div><div class="resume-identity"><span class="resume-avatar"></span><span><strong>Candidate profile</strong><small>Experience and projects</small></span></div><div class="resume-lines"><i></i><i></i><i></i></div><div class="example-micro-label">KEY SKILLS</div><div class="resume-chips"><span>Java</span><span>Spring Boot</span><span>REST APIs</span><span>SQL</span></div></div></div><div class="example-caption"><h3>Resume analysis preview</h3><p>Relevant skills and project experience brought into focus.</p></div></article><article class="example-card"><div class="example-frame interview-frame"><div class="interview-topline"><span class="live-indicator">LIVE &bull; 04:12</span><span>Video interview</span></div><div class="interview-scene"><div class="avatar-portrait"></div><div class="interview-content"><div class="example-micro-label">INTERVIEWER</div><div class="waveform"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="question-bubble">Walk me through how you handled caching in your recent project.</div></div></div></div><div class="example-caption"><h3>Live video or text</h3><p>Practice a focused five-minute conversation with natural follow-ups.</p></div></article><article class="example-card"><div class="example-frame score-frame"><div class="score-mini"><div class="score-mini-head"><span>Interview scorecard</span><span>Backend role</span></div><div class="score-mini-value">82/100 <small>Overall score</small></div><div class="example-micro-label">MISSING SKILLS</div><div class="score-tags"><span>System Design</span><span>Redis</span></div><div class="score-next"><strong>Next Project</strong>Build a cache-backed API and measure its performance.</div></div></div><div class="example-caption"><h3>Actionable scorecard</h3><p>See skill gaps and a practical project direction in one report.</p></div></article></div></section></div>''',
      unsafe_allow_html=True,
    )

    st.markdown(
        '''<section id="features" class="section"><div class="section-heading"><h2>Practice that gets specific</h2><p>Useful preparation starts with your experience and ends with something you can act on.</p></div><div class="feature-grid"><article class="feature-card"><span class="feature-icon"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="6" width="13" height="12" rx="2" stroke="currentColor" stroke-width="1.8"/><path d="m16 10 5-3v10l-5-3" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></span><div><h3>Video or Text Mode</h3><p>Practice speaking with a live avatar or type structured answers at your own pace.</p></div></article><article class="feature-card"><span class="feature-icon"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 4h14v16H5z" stroke="currentColor" stroke-width="1.8"/><path d="M8 8h8M8 12h5m-5 4h8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></span><div><h3>Per-Answer Feedback</h3><p>See what came across clearly and where a more concrete, structured explanation would help.</p></div></article><article class="feature-card"><span class="feature-icon"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" stroke="currentColor" stroke-width="1.8"/><path d="m15.5 15.5 5 5M8 10.5h5m-2.5-2.5v5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></span><div><h3>Resume Skill Gap Analysis</h3><p>Compare your resume evidence with the technical and role-relevant skills your target job calls for.</p></div></article><article class="feature-card"><span class="feature-icon"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 3v3m0 12v3M3 12h3m12 0h3M5.64 5.64l2.12 2.12m8.48 8.48 2.12 2.12m0-12.72-2.12 2.12m-8.48 8.48-2.12 2.12" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.8"/></svg></span><div><h3>One Next Project</h3><p>Turn your most important skill gap into one focused portfolio project to build next.</p></div></article></div></section>''',
        unsafe_allow_html=True,
    )

    st.markdown(
        '''<div id="scorecard" class="showcase-band"><section class="section"><div class="showcase-grid"><div class="report-preview"><span class="report-kicker">Your interview report</span><h3>Backend Developer Scorecard</h3><div class="report-score-row"><span class="report-score">82/100</span><span class="report-score-label">Overall interview score</span></div><div class="report-stats"><div class="report-stat"><span>Technical skills</span><strong>8/10</strong></div><div class="report-stat"><span>Communication</span><strong>9/10</strong></div><div class="report-stat"><span>Role fit</span><strong>7/10</strong></div></div><div class="report-subtitle">Skills to strengthen</div><div class="skill-tags"><span>System design</span><span>Observability</span><span>Testing strategy</span></div><div class="next-project"><strong>Next project to build</strong><span>Design a small service with caching, metrics, and load tests to practice production trade-offs.</span></div></div><div class="showcase-copy"><h2>Walk away knowing exactly what to fix</h2><p>Turn an interview attempt into a practical plan. Review a role-aware score, identify areas to improve, and keep a portable copy of your results.</p><ul class="checklist"><li><span class="check">✓</span><span>Exportable Markdown report for your records</span></li><li><span class="check">✓</span><span>Role-calibrated score breakdown across key dimensions</span></li><li><span class="check">✓</span><span>Actionable next steps to guide your preparation</span></li></ul></div></div></section></div>''',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<footer class="landing-footer"><span class="brand">{LOGO_SVG}<span>AI Interviewer</span></span><span>Built for focused interview preparation.</span></footer>',
        unsafe_allow_html=True,
    )