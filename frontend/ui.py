import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend" / "src"))
import streamlit as st
from main import stream_filing_limit, search_web_results

st.set_page_config(page_title="Timely Filing Limit Assistant", page_icon="🏥", layout="centered")

# Inject CSS
st.markdown("""
<style>
@import url("https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&family=Inter:wght@400;500&display=swap");

/*  force full dark canvas  */
html, body,
[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > section,
[data-testid="stAppViewContainer"] > section > div,
[data-testid="block-container"] {
    background: #0d0221 !important;
    color: #e2e8f0 !important;
}
[data-testid="stHeader"]  { background: transparent !important; }
[data-testid="stToolbar"] { display: none !important; }
.block-container { padding-top: 1.5rem !important; max-width: 800px !important; }

/*  make ALL text white  */
*, *::before, *::after { color: inherit; }
p, span, div, label, li { color: #e2e8f0 !important; }

/*  hero  */
.hero {
    background: linear-gradient(135deg,#7209b7,#f72585 55%,#4cc9f0);
    border-radius:18px; padding:2rem 1.5rem; text-align:center;
    box-shadow:0 0 50px rgba(247,37,133,.4); margin-bottom:1.4rem;
}
.hero h1 { font-family:"Space Grotesk",sans-serif; font-size:2rem;
    font-weight:700; color:#fff !important; margin:0 0 .3rem 0;
    text-shadow:0 2px 20px rgba(0,0,0,.4); }
.hero p  { font-size:.9rem; color:rgba(255,255,255,.88) !important; margin:0; }

# /*  glass card  */
# .card {
#     background:rgba(255,255,255,.06); border:1px solid rgba(247,37,133,.3);
#     border-radius:16px; padding:1.6rem; margin-bottom:1.2rem;
#     box-shadow:0 4px 24px rgba(0,0,0,.5);
# }
.card-label {
    font-size:.68rem; font-weight:700; letter-spacing:2px;
    text-transform:uppercase; color:#f72585 !important; margin-bottom:.8rem;
}

/*  Streamlit form widgets  */
[data-testid="stForm"] { border:none !important; padding:0 !important; background:transparent !important; }

/* selectbox */
[data-testid="stSelectbox"] label p { color:#c0b8d4 !important; font-size:.82rem !important; font-weight:600 !important; }
[data-testid="stSelectbox"] > div > div {
    background:rgba(255,255,255,.08) !important; border:1px solid rgba(247,37,133,.35) !important;
    border-radius:10px !important; color:#fff !important;
}
[data-testid="stSelectbox"] > div > div svg { fill:#f72585 !important; }
[data-testid="stSelectbox"] > div > div:focus-within {
    border-color:#f72585 !important; box-shadow:0 0 0 3px rgba(247,37,133,.2) !important;
}

/* improve dropdown text contrast – selected value */
[data-testid="stSelectbox"] div[role="button"] span,
[data-testid="stSelectbox"] select,
[data-testid="stSelectbox"] option {
    color:#ffffff !important;
}
[data-testid="stSelectbox"] option {
    background:#0d0221 !important;
}

/* dropdown popup – aggressive global override for portal-rendered menus */
div[data-baseweb="popover"] { background:#1a0533 !important; }
div[data-baseweb="popover"] * { background:#1a0533 !important; color:#ffffff !important; }

div[data-baseweb="menu"],
ul[data-baseweb="menu"] {
    background:#1a0533 !important;
    border:1px solid rgba(247,37,133,.4) !important;
    border-radius:10px !important;
}
div[data-baseweb="menu"] *,
ul[data-baseweb="menu"] * {
    background:#1a0533 !important;
    color:#ffffff !important;
}
li[role="option"],
[data-baseweb="option"] {
    background:#1a0533 !important;
    color:#ffffff !important;
}
li[role="option"]:hover,
[data-baseweb="option"]:hover {
    background:rgba(247,37,133,.3) !important;
    color:#ffffff !important;
}
li[role="option"][aria-selected="true"],
[data-baseweb="option"][aria-selected="true"] {
    background:rgba(114,9,183,.45) !important;
    color:#ffffff !important;
}

/* text input */
[data-testid="stTextInput"] label p { color:#c0b8d4 !important; font-size:.82rem !important; font-weight:600 !important; }
[data-testid="stTextInput"] > div {
    background:#1a0533 !important; border:1px solid rgba(247,37,133,.35) !important;
    border-radius:10px !important;
}
[data-testid="stTextInput"] input {
    background:#1a0533 !important; border:none !important;
    border-radius:10px !important; color:#ffffff !important; padding:.5rem .9rem !important;
}
[data-testid="stTextInput"] input::placeholder { color:rgba(255,255,255,.35) !important; }
[data-testid="stTextInput"] > div:focus-within {
    border-color:#f72585 !important; box-shadow:0 0 0 3px rgba(247,37,133,.2) !important;
}

/* submit button */
[data-testid="stFormSubmitButton"] > button {
    background:linear-gradient(135deg,#f72585,#7209b7) !important;
    color:#fff !important; border:none !important; border-radius:12px !important;
    font-size:.95rem !important; font-weight:700 !important;
    padding:.65rem 1.5rem !important; width:100% !important;
    box-shadow:0 4px 20px rgba(247,37,133,.45) !important; transition:transform .15s !important;
}
[data-testid="stFormSubmitButton"] > button:hover { transform:translateY(-2px) !important; }

/* download button */
[data-testid="stDownloadButton"] > button {
    background:linear-gradient(135deg,#4cc9f0,#4361ee) !important;
    color:#fff !important; border:none !important; border-radius:12px !important;
    font-weight:700 !important; box-shadow:0 4px 18px rgba(76,201,240,.4) !important;
}

/* metrics */
[data-testid="stMetric"] {
    background:rgba(255,255,255,.07) !important; border:1px solid rgba(76,201,240,.25) !important;
    border-radius:12px !important; padding:.9rem 1.1rem !important;
}
[data-testid="stMetricLabel"] p { color:#94a3b8 !important; font-size:.72rem !important;
    text-transform:uppercase; letter-spacing:1px; }
[data-testid="stMetricValue"] { color:#4cc9f0 !important; font-size:1.1rem !important; font-weight:700 !important; }

/* tabs */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background:rgba(255,255,255,.05) !important; border-radius:12px !important;
    padding:3px !important; gap:3px !important; border-bottom:none !important;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    background:transparent !important; color:rgba(255,255,255,.5) !important;
    border-radius:9px !important; font-weight:600 !important;
    padding:.45rem 1rem !important; border:none !important;
}
[data-testid="stTabs"] [aria-selected="true"] {
    background:linear-gradient(135deg,#f72585,#7209b7) !important;
    color:#fff !important; box-shadow:0 3px 14px rgba(247,37,133,.45) !important;
}
[data-testid="stTabs"] [data-baseweb="tab-panel"] {
    background:rgba(255,255,255,.03) !important; border-radius:0 0 12px 12px !important;
    padding:1.2rem !important; border:1px solid rgba(247,37,133,.15) !important; border-top:none !important;
}

/* expander */
[data-testid="stExpander"] {
    background:rgba(255,255,255,.04) !important; border:1px solid rgba(76,201,240,.2) !important;
    border-radius:10px !important; margin-bottom:.6rem !important;
}
details summary p { color:rgba(255,255,255,.88) !important; font-weight:600 !important; }
details[open] > summary ~ div { background:transparent !important; }

/* spinner */
[data-testid="stSpinner"] > div > p { color:#f72585 !important; font-weight:600 !important; }

/* markdown inside tabs */
.stMarkdown p, .stMarkdown li { color:rgba(255,255,255,.85) !important; line-height:1.7 !important; }
.stMarkdown h1,.stMarkdown h2,.stMarkdown h3 { color:#fff !important; }
.stMarkdown strong { color:#4cc9f0 !important; }
.stMarkdown a { color:#f72585 !important; }

/* alert / info */
[data-testid="stAlert"] {
    background:rgba(76,201,240,.08) !important; border:1px solid rgba(76,201,240,.3) !important;
    border-radius:10px !important;
}
[data-testid="stAlert"] p { color:rgba(255,255,255,.85) !important; }

/* warning */
[data-testid="stAlert"][kind="warning"] { border-color:rgba(247,37,133,.4) !important; }

/* divider */
hr { border-color:rgba(247,37,133,.2) !important; }

/* scrollbar */
::-webkit-scrollbar { width:5px; }
::-webkit-scrollbar-track { background:#0d0221; }
::-webkit-scrollbar-thumb { background:#7209b7; border-radius:3px; }
::-webkit-scrollbar-thumb:hover { background:#f72585; }

/* pill badge */
.pill {
    display:inline-block; background:rgba(247,37,133,.15);
    border:1px solid rgba(247,37,133,.4); border-radius:999px;
    padding:.2rem .8rem; font-size:.72rem; font-weight:700;
    color:#f72585 !important; letter-spacing:1px; text-transform:uppercase; margin-bottom:.5rem;
}
.note { font-size:.78rem; color:rgba(255,255,255,.4) !important; margin-bottom:.8rem; }
.src-url a { color:#4cc9f0 !important; font-size:.78rem; word-break:break-all; }
</style>
""", unsafe_allow_html=True)

#  Data 
US_STATES = [
    "Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut",
    "Delaware","Florida","Georgia","Hawaii","Idaho","Illinois","Indiana","Iowa",
    "Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan",
    "Minnesota","Mississippi","Missouri","Montana","Nebraska","Nevada",
    "New Hampshire","New Jersey","New Mexico","New York","North Carolina",
    "North Dakota","Ohio","Oklahoma","Oregon","Pennsylvania","Rhode Island",
    "South Carolina","South Dakota","Tennessee","Texas","Utah","Vermont",
    "Virginia","Washington","West Virginia","Wisconsin","Wyoming","District of Columbia",
]
NETWORK_TYPES = [
    "In-Network","Out-of-Network","HMO (Health Maintenance Organization)",
    "PPO (Preferred Provider Organization)","EPO (Exclusive Provider Organization)",
    "POS (Point of Service)","Medicaid","Medicare","TRICARE",
    "Workers' Compensation","Unknown / Not Sure",
]

#  Hero 
st.markdown("""
<div class="hero">
  <h1>&#x1F3E5;&nbsp; Timely Filing Limit Assistant</h1>
  <p>AI-powered deadlines &middot; Real-time web search &middot; GPT-4o mini + Tavily</p>
</div>
""", unsafe_allow_html=True)

#  Form 
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="card-label">&#10022;&nbsp; Claim Details</div>', unsafe_allow_html=True)

with st.form("filing_form"):
    col1, col2 = st.columns(2)
    with col1:
        insurance_input = st.text_input("Insurance / Payer", placeholder="e.g., Aetna, UnitedHealthcare, Medicaid")
        state = st.selectbox("State", US_STATES, index=US_STATES.index("Texas"))
    with col2:
        network_type = st.selectbox("Network Type", NETWORK_TYPES, index=0)
        st.write("")
        st.write("")
        submitted = st.form_submit_button("🔍  Get Filing Limit", use_container_width=True)

st.markdown("</div>", unsafe_allow_html=True)

#  Results 
if submitted:
    insurance_name = insurance_input.strip()
    if not insurance_name:
        st.warning("Please select or enter a payer name.")
        st.stop()

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-label">&#10022;&nbsp; Query Summary</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("Payer", insurance_name)
    c2.metric("State", state)
    c3.metric("Network", network_type.split(" (")[0])
    st.markdown("</div>", unsafe_allow_html=True)

    with st.spinner("🌐  Fetching latest filing limits from the web..."):
        web_results = search_web_results(insurance_name, state, network_type)

    tab_ai, tab_web = st.tabs(["🤖  AI Analysis", "🌐  Web Search Results"])

    full_ai_response = ""
    with tab_ai:
        st.markdown('<div class="pill">GPT-4o mini &middot; Tavily grounded</div>', unsafe_allow_html=True)
        st.markdown('<div class="note">Real-time web context injected &mdash; synthesized by the AI.</div>', unsafe_allow_html=True)
        box = st.empty()
        with st.spinner("✨  Generating..."):
            for chunk in stream_filing_limit(insurance_name, state, network_type, web_results=web_results):
                full_ai_response += chunk
                box.markdown(full_ai_response)

    with tab_web:
        st.markdown('<div class="pill">Tavily &middot; Live Web</div>', unsafe_allow_html=True)
        if not web_results:
            st.info("No results found.")
        else:
            for i, r in enumerate(web_results, 1):
                with st.expander(f"**{i}. {r['title']}**", expanded=(i == 1)):
                    st.markdown(f'<div class="src-url"><a href="{r["url"]}" target="_blank">{r["url"]}</a></div>', unsafe_allow_html=True)
                    st.write(r["content"])

    st.write("")
    web_text = "\n\n".join(f"[{i+1}] {r['title']}\n{r['url']}\n{r['content']}" for i, r in enumerate(web_results))
    report = f"TIMELY FILING LIMIT REPORT\nPayer: {insurance_name} | State: {state} | Network: {network_type}\n{'='*60}\n\nAI ANALYSIS\n{'-'*40}\n{full_ai_response}\n\nWEB SEARCH RESULTS\n{'-'*40}\n{web_text}"
    st.download_button("⬇️  Download Full Report", data=report,
        file_name=f"filing_limit_{insurance_name.replace(' ','_')}_{state}.txt",
        mime="text/plain", use_container_width=True)

#  Footer 
st.markdown("""
<div style="text-align:center;margin-top:2rem;padding:1rem;
     background:rgba(255,255,255,.03);border-radius:12px;
     border:1px solid rgba(247,37,133,.12);">
  <span style="font-size:.76rem;color:rgba(255,255,255,.3);">
    ⚠️ General guidance only &mdash; always verify directly with the payer.
  </span>
</div>
""", unsafe_allow_html=True)
