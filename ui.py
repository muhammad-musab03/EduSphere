"""Shared visual system and small UI helpers for EduSphere."""
import logging
import streamlit as st

logger = logging.getLogger("edusphere")


def apply_theme():
    """Apply one consistent, responsive theme to every page."""
    st.markdown(r'''<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
    :root{--ink:#252a30;--muted:#727b85;--paper:#e9eaec;--white:#fff;--line:#d8dadd;--navy:#191c20;--navy2:#2a2f35;--blue:#424a53;--accent:#aeb5bd;--sage:#789da9;--shadow:0 14px 34px rgba(9,28,52,.10)}
    html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
    .stApp{color:var(--ink);background:radial-gradient(ellipse at 88% 0%,rgba(76,83,91,.13),transparent 28%),radial-gradient(ellipse at 5% 32%,rgba(112,118,125,.12),transparent 30%),linear-gradient(145deg,#f0f0f1 0%,#e4e5e6 52%,#eeeeef 100%);background-attachment:fixed}
    .stApp:before{content:'';position:fixed;pointer-events:none;inset:0;z-index:0;opacity:.22;background:linear-gradient(115deg,transparent 0%,rgba(255,255,255,.45) 48%,transparent 72%);background-size:220% 100%;animation:ambientFlow 24s ease-in-out infinite}
    .block-container{max-width:1420px;padding-top:1.5rem;padding-bottom:3.2rem;position:relative;z-index:1}
    h1,h2,h3,h4{font-family:'Manrope',sans-serif!important;letter-spacing:-.035em;color:var(--ink)}
    h1{font-weight:800!important}h2{font-size:1.45rem!important;font-weight:800!important}h3{font-size:1.13rem!important;font-weight:750!important}
    p,li,label{line-height:1.55}
    [data-testid="stSidebar"]{background:linear-gradient(165deg,#171a1e 0%,#252a30 58%,#353c44 100%);border-right:1px solid rgba(255,255,255,.09);box-shadow:8px 0 28px rgba(16,35,56,.10)}
    [data-testid="stSidebar"]:before{content:'';position:absolute;inset:0;pointer-events:none;background:radial-gradient(circle at 10% 8%,rgba(165,173,182,.16),transparent 30%),linear-gradient(180deg,transparent 55%,rgba(255,255,255,.035))}
    [data-testid="stSidebar"] *{color:#f4f7f9}
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#c5d1db!important}
    [data-testid="stSidebar"] [data-testid="stPageLink"] a{border:1px solid transparent;border-radius:12px!important;padding:.58rem .72rem!important;margin:.12rem 0;transition:all .22s ease;background:rgba(255,255,255,.025)}
    [data-testid="stSidebar"] [data-testid="stPageLink"] a:hover{background:linear-gradient(110deg,rgba(126,134,143,.28),rgba(255,255,255,.09))!important;border-color:rgba(184,190,197,.32);transform:translateX(3px)}
    [data-testid="stSidebar"] [data-testid="stButton"] button{background:linear-gradient(120deg,#30363d,#4a525c);border:1px solid #626b76;color:#fff;border-radius:11px}
    .brand-panel{position:relative;overflow:hidden;padding:15px 14px;margin:0 0 18px;border:1px solid rgba(255,255,255,.13);border-radius:16px;background:linear-gradient(135deg,rgba(143,151,160,.22),rgba(255,255,255,.045));box-shadow:0 10px 26px rgba(0,0,0,.12)}
    .brand-panel:after{content:'';position:absolute;width:95px;height:95px;border:1px solid rgba(185,191,198,.28);border-radius:50%;right:-34px;top:-48px;box-shadow:0 0 0 13px rgba(185,191,198,.045),0 0 0 28px rgba(185,191,198,.03)}
    .brand-name{font:800 1.02rem 'Manrope',sans-serif;letter-spacing:-.03em;color:#fff}.brand-sub{font-size:.72rem;color:#c6d1da;margin-top:3px}
    [data-testid="stMetric"]{position:relative;overflow:hidden;background:linear-gradient(145deg,#ffffff 0%,#ececed 100%);border:1px solid #e0e7ec;border-radius:17px;padding:17px 19px;box-shadow:0 8px 25px rgba(24,45,65,.06);transition:transform .24s ease,box-shadow .24s ease,border-color .24s ease}
    [data-testid="stMetric"]:after{content:'';position:absolute;left:0;top:0;bottom:0;width:3px;background:linear-gradient(180deg,#929ba5,#424a53);opacity:.8}
    [data-testid="stMetric"]:hover{transform:translateY(-4px);box-shadow:0 15px 30px rgba(24,45,65,.11);border-color:#c9cdd1}
    [data-testid="stMetricLabel"]{color:#737b84!important;font-weight:700}[data-testid="stMetricValue"]{color:#18283a!important;font-family:'Manrope',sans-serif;font-weight:800}
    [data-testid="stForm"],[data-testid="stExpander"],[data-testid="stVerticalBlockBorderWrapper"]{background:linear-gradient(145deg,rgba(255,255,255,.96),rgba(235,241,248,.94));border:1px solid #dedfe1;border-radius:17px;box-shadow:0 7px 22px rgba(24,45,65,.045)}
    [data-testid="stForm"]{padding:20px 22px}[data-testid="stExpander"]{overflow:hidden;transition:box-shadow .2s ease,border-color .2s ease}[data-testid="stExpander"]:hover{box-shadow:0 10px 25px rgba(24,45,65,.075);border-color:#c9cdd1}
    [data-testid="stDataFrame"],[data-testid="stTable"]{border:1px solid #dfe0e2;border-radius:14px;overflow:hidden;box-shadow:0 5px 18px rgba(24,45,65,.04)}
    .stButton>button,.stDownloadButton>button,[data-testid="stFormSubmitButton"] button{position:relative;overflow:hidden;border-radius:11px;font-weight:750;border:1px solid #d5d7da;padding:.58rem 1rem;box-shadow:0 4px 12px rgba(25,43,60,.06);transition:transform .2s ease,box-shadow .2s ease,filter .2s ease}
    .stButton>button:hover,.stDownloadButton>button:hover,[data-testid="stFormSubmitButton"] button:hover{transform:translateY(-2px);box-shadow:0 9px 19px rgba(25,43,60,.13);filter:saturate(1.06)}
    .stButton>button[kind="primary"],[data-testid="stFormSubmitButton"] button[kind="primary"]{background:linear-gradient(115deg,#252a30,#4b535d);color:#fff;border:1px solid #626b75}
    .stDownloadButton>button{background:linear-gradient(115deg,#252a30,#4b535d);color:#fff;border:1px solid #626b75}
    input,textarea,[data-baseweb="select"]>div{border-radius:10px!important}
    [data-baseweb="input"]>div,[data-baseweb="textarea"]>div,[data-baseweb="select"]>div{border-color:#d7d9dc!important;background:#fff!important;transition:border-color .18s ease,box-shadow .18s ease}
    [data-baseweb="input"]>div:focus-within,[data-baseweb="textarea"]>div:focus-within,[data-baseweb="select"]>div:focus-within{border-color:#7b838c!important;box-shadow:0 0 0 3px rgba(92,99,107,.13)!important}
    [data-testid="stTabs"] [data-baseweb="tab-list"]{gap:7px;background:linear-gradient(120deg,#e5e6e7,#f1f1f2);padding:7px;border:1px solid #dfe0e2;border-radius:14px}
    [data-testid="stTabs"] button[role="tab"]{border-radius:10px;padding:.58rem .95rem;color:#606a74;font-weight:700;transition:all .2s ease}
    [data-testid="stTabs"] button[role="tab"][aria-selected="true"]{background:linear-gradient(115deg,#252a30,#4b535d);color:#fff;box-shadow:0 5px 13px rgba(40,45,51,.16)}
    [data-testid="stTabs"] [data-baseweb="tab-highlight"]{display:none}
    [data-testid="stAlert"]{border-radius:13px;border:1px solid rgba(100,120,130,.17)}
    [data-testid="stChatMessage"]{border:1px solid #e0e7ed;border-radius:15px;padding:12px 15px;background:linear-gradient(145deg,#fff,#f5f5f5);box-shadow:0 5px 16px rgba(24,45,65,.04)}
    [data-testid="stProgressBar"]>div>div{background:linear-gradient(90deg,#4b535d,#aeb5bd)}
    [data-testid="stCheckbox"] label,[data-testid="stRadio"] label{font-weight:600}
    hr{border-color:#dfe0e2!important;opacity:.9}
    .hero{position:relative;isolation:isolate;overflow:hidden;display:flex;align-items:center;justify-content:space-between;gap:24px;padding:30px 34px;border-radius:23px;background:linear-gradient(112deg,#171a1e 0%,#292f36 62%,#424a53 100%);color:#fff;margin-bottom:24px;box-shadow:0 17px 40px rgba(23,39,55,.17);border:1px solid rgba(255,255,255,.13)}
    .hero:before{content:'';position:absolute;z-index:-1;inset:0;background:linear-gradient(110deg,transparent 25%,rgba(255,255,255,.085) 48%,transparent 68%);transform:translateX(-110%);animation:heroSweep 9s ease-in-out infinite}
    .hero:after{content:'';position:absolute;z-index:-1;width:390px;height:390px;border-radius:50%;right:-130px;top:-235px;border:1px solid rgba(205,210,215,.18);box-shadow:0 0 0 24px rgba(205,210,215,.035),0 0 0 52px rgba(205,210,215,.025)}
    .hero-copy{position:relative;z-index:2}.hero .eyebrow{color:#c0c5cb;text-transform:uppercase;letter-spacing:.16em;font-size:.7rem;font-weight:800}
    .hero h1{color:#fff!important;margin:.35rem 0 .45rem;font-size:clamp(1.8rem,3vw,2.55rem)}.hero p{color:#e0e2e4;margin:0;max-width:720px;line-height:1.6}
    .eagle-wrap{position:relative;z-index:2;min-width:140px;width:150px;height:125px;display:grid;place-items:center}.eagle{font-size:5.1rem;filter:drop-shadow(0 12px 13px rgba(0,0,0,.28));animation:eagleGlide 4.4s ease-in-out infinite;transform-origin:center}.eagle-orbit{position:absolute;width:116px;height:116px;border:1px solid rgba(220,205,180,.38);border-radius:50%;animation:orbit 7s linear infinite}.eagle-orbit:after{content:'';position:absolute;width:7px;height:7px;left:15px;top:18px;border-radius:50%;background:#d4bd9d;box-shadow:0 0 12px rgba(212,189,157,.7)}
    .section-kicker{font-size:.7rem;text-transform:uppercase;letter-spacing:.15em;color:#8b704b;font-weight:800;margin-bottom:.45rem}
    .home-card,.step-card{position:relative;overflow:hidden;height:100%;padding:19px 20px;border-radius:17px;background:linear-gradient(145deg,#ffffff 0%,#ececed 100%);border:1px solid #dfe0e2;box-shadow:0 7px 20px rgba(27,43,57,.055);transition:transform .24s ease,box-shadow .24s ease,border-color .24s ease}
    .home-card:before,.step-card:before{content:'';position:absolute;left:0;top:0;right:0;height:3px;background:linear-gradient(90deg,#4b535d,#8d969f,#b3b9bf);opacity:.78}
    .home-card:hover,.step-card:hover{transform:translateY(-4px);box-shadow:0 14px 28px rgba(27,43,57,.11);border-color:#cbd9e2}
    .home-card{min-height:145px}.home-card h4{margin:0 0 8px;color:#343a40;font-family:'Manrope',sans-serif}.home-card p,.muted-note{margin:0;color:#737b84;font-size:.9rem;line-height:1.5}
    .step-number{display:inline-grid;place-items:center;width:27px;height:27px;border-radius:50%;background:linear-gradient(145deg,#e1e2e4,#f0f0f1);color:#4b535d;font-weight:800;margin-bottom:8px}
    .status-pill{display:inline-block;padding:7px 12px;border-radius:999px;font-size:.82rem;font-weight:800;background:#e5f2ed;color:#24634b;border:1px solid #c7e4d7}.status-pill.off{background:#ebeced;color:#555e68;border-color:#d5d7da}
    /* EduSphere visual refinements */
    .stButton>button,.stDownloadButton>button,[data-testid="stFormSubmitButton"] button,[data-testid="stPageLink"] a{background:linear-gradient(115deg,#252a30,#4b535d)!important;color:#fff!important;border:1px solid #626b75!important;font-weight:800!important;box-shadow:0 6px 16px rgba(8,38,74,.16)!important}
    .stButton>button p,.stDownloadButton>button p,[data-testid="stPageLink"] a p{color:#fff!important;font-weight:800!important}
    [data-testid="stMetric"]{border-radius:20px;background:linear-gradient(145deg,#fff 0%,#e5edf6 100%);border-color:#d2deea}
    [data-testid="stMetric"]:before{content:'';position:absolute;right:14px;top:14px;width:34px;height:34px;border-radius:50%;background:linear-gradient(145deg,#d9eafa,#f4f8fc);border:1px solid #c5d9ec;box-shadow:inset 0 1px 4px rgba(20,60,100,.08)}
    [data-testid="stMetricLabel"]{font-size:.82rem!important;color:#505861!important;font-weight:800!important;letter-spacing:.02em}
    [data-testid="stMetricValue"]{font-size:1.85rem!important;color:#252a30!important;font-weight:850!important}
    .section-kicker{color:#4b535d;font-weight:900;letter-spacing:.17em}
    .home-card h4,.step-card b{color:#30363d!important;font-weight:850!important}
    .home-card p,.step-card .muted-note,.muted-note{color:#626b74!important}
    .hero h1{font-weight:900!important;text-shadow:0 2px 12px rgba(0,0,0,.12)}
    .hero .eyebrow{color:#c9cdd1!important}
    .hero p{color:#e5e6e8!important}
    .circular-progress{--progress:0%;width:116px;height:116px;border-radius:50%;display:grid;place-items:center;margin:8px auto 12px;background:conic-gradient(#535c66 var(--progress),#dedfe1 0);box-shadow:0 8px 22px rgba(40,45,51,.12);position:relative}
    .circular-progress:before{content:'';position:absolute;inset:10px;border-radius:50%;background:linear-gradient(145deg,#fff,#eeeeef);box-shadow:inset 0 2px 7px rgba(40,45,51,.08)}
    .circular-progress span{position:relative;z-index:1;color:#292f35;font:900 1.35rem 'Manrope',sans-serif}
    .circle-caption{text-align:center;color:#626b74;font-size:.78rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase}
    @keyframes eagleGlide{0%,100%{transform:translateY(4px) rotate(-4deg)}50%{transform:translateY(-9px) rotate(4deg)}}
    @keyframes orbit{0%{transform:rotate(0deg) scale(.94)}50%{transform:rotate(180deg) scale(1.04)}100%{transform:rotate(360deg) scale(.94)}}
    @keyframes heroSweep{0%,65%,100%{transform:translateX(-110%)}82%{transform:translateX(110%)}}
    @keyframes ambientFlow{0%,100%{background-position:0% 0}50%{background-position:100% 0}}
    @media(max-width:700px){.block-container{padding-top:1rem}.hero{padding:22px 20px}.eagle-wrap{min-width:76px;width:80px;height:85px}.eagle{font-size:3.4rem}.eagle-orbit{width:70px;height:70px}.hero p{font-size:.88rem}.home-card{min-height:125px}[data-testid="stTabs"] [data-baseweb="tab-list"]{overflow-x:auto}}
    @media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
    </style>''', unsafe_allow_html=True)
    with st.sidebar:
        st.markdown('<div class="brand-panel"><div class="brand-name">🎓 EduSphere</div><div class="brand-sub">Your teaching workspace</div></div>', unsafe_allow_html=True)


def page_header(title, subtitle, icon="🎓"):
    st.markdown(
        f'<div class="hero"><div class="hero-copy"><div class="eyebrow">EduSphere · Your teaching workspace</div>'
        f'<h1>{icon} {title}</h1><p>{subtitle}</p></div>'
        '<div class="eagle-wrap"><div class="eagle-orbit"></div><div class="eagle">🎓</div></div></div>',
        unsafe_allow_html=True,
    )


def home_header():
    st.markdown(
        '<div class="hero"><div class="hero-copy"><div class="eyebrow">Plan · Teach · Track · Improve</div>'
        '<h1>EduSphere</h1><p>Your intelligent teaching workspace for student records, attendance, assessments and lesson preparation.</p></div>'
        '<div class="eagle-wrap"><div class="eagle-orbit"></div><div class="eagle">🎓</div></div></div>',
        unsafe_allow_html=True,
    )


def show_error(message, error=None):
    """Keep technical details in server logs, not on the user's screen."""
    if error is not None:
        logger.error(message, exc_info=(type(error), error, error.__traceback__))
    st.error(message)


def ai_setup_notice():
    st.info("AI features are not configured yet. Your student, attendance and marks tools are still available. An app administrator can enable AI features in the app settings.")
