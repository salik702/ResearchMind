import streamlit as st
import time
from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMind · AI Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: #e8e4dc;
}

/* ── Animated gradient-mesh background ── */
.stApp {
    background: #08080c;
    background-image:
        radial-gradient(ellipse 70% 45% at 15% -8%, rgba(255,140,50,0.16) 0%, transparent 60%),
        radial-gradient(ellipse 55% 40% at 85% 8%, rgba(255,90,26,0.10) 0%, transparent 55%),
        radial-gradient(ellipse 65% 50% at 90% 105%, rgba(255,80,30,0.10) 0%, transparent 55%),
        radial-gradient(ellipse 50% 35% at 5% 100%, rgba(255,140,50,0.07) 0%, transparent 60%);
    background-attachment: fixed;
    position: relative;
}

/* subtle animated noise-grain overlay for texture */
.stApp::before {
    content: '';
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    opacity: 0.035;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
}

/* ensure actual app content always sits above background layers */
.stApp > div, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    position: relative;
    z-index: 1;
}

/* ── Hide default streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem 4rem; max-width: 1240px; }

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(14px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes pulseGlow {
    0%, 100% { box-shadow: 0 0 0 0 rgba(255,140,50,0.35); }
    50%      { box-shadow: 0 0 0 6px rgba(255,140,50,0); }
}
@keyframes shimmer {
    0%   { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}
@media (prefers-reduced-motion: reduce) {
    * { animation: none !important; transition: none !important; }
}

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3.2rem 0 2.2rem;
    position: relative;
    animation: fadeUp 0.6s ease-out;
}
.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: #ff8c32;
    margin-bottom: 1.1rem;
    padding: 0.35rem 0.9rem;
    border: 1px solid rgba(255,140,50,0.25);
    border-radius: 100px;
    background: rgba(255,140,50,0.06);
}
.hero-eyebrow .dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: #ff8c32;
    animation: pulseGlow 2.2s infinite;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.8rem, 6vw, 5.2rem);
    font-weight: 800;
    line-height: 0.98;
    letter-spacing: -0.03em;
    color: #f0ebe0;
    margin: 0 0 1.1rem;
}
.hero h1 span {
    background: linear-gradient(120deg, #ff8c32, #ff5a1a 45%, #ffb066);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}
.hero-sub {
    font-size: 1.08rem;
    font-weight: 300;
    color: #a8a09650;
    color: #aca397;
    max-width: 540px;
    margin: 0 auto;
    line-height: 1.7;
}

/* ── Metrics strip ── */
.metrics-strip {
    display: flex;
    justify-content: center;
    gap: 2.5rem;
    margin: 2rem 0 0.5rem;
    flex-wrap: wrap;
}
.metric-item {
    text-align: center;
}
.metric-num {
    font-family: 'Syne', sans-serif;
    font-size: 1.7rem;
    font-weight: 700;
    color: #ff8c32;
    line-height: 1;
}
.metric-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #706860;
    margin-top: 0.35rem;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,140,50,0.3), transparent);
    margin: 2.2rem 0;
}

/* ── Glass input card ── */
.input-card {
    background: linear-gradient(160deg, rgba(255,255,255,0.045), rgba(255,255,255,0.015));
    border: 1px solid rgba(255,140,50,0.18);
    border-radius: 18px;
    padding: 2.1rem 2.5rem;
    margin-bottom: 1.2rem;
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.04);
    animation: fadeUp 0.6s ease-out 0.1s both;
}

/* ── Streamlit input overrides ── */
.stTextInput > div > div > input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,140,50,0.25) !important;
    border-radius: 10px !important;
    color: #f0ebe0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}
.stTextInput > div > div > input:focus {
    border-color: #ff8c32 !important;
    box-shadow: 0 0 0 3px rgba(255,140,50,0.14) !important;
}
.stTextInput > label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: #ff8c32 !important;
    font-weight: 500 !important;
}

/* ── Button ── */
.stButton > button {
    background: linear-gradient(135deg, #ff8c32 0%, #ff5a1a 100%) !important;
    background-size: 200% 100% !important;
    color: #0a0a0f !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.04em !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.7rem 2.2rem !important;
    cursor: pointer !important;
    transition: transform 0.15s, box-shadow 0.15s, background-position 0.4s !important;
    box-shadow: 0 4px 24px rgba(255,140,50,0.35) !important;
    width: 100%;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 32px rgba(255,140,50,0.45) !important;
    background-position: 100% 0 !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}
.stButton > button:focus-visible {
    outline: 2px solid #ffb066 !important;
    outline-offset: 2px !important;
}

/* ── Example chips ── */
.chip-row {
    display: flex;
    gap: 0.5rem;
    flex-wrap: wrap;
    align-items: center;
    margin-bottom: 1.8rem;
    animation: fadeUp 0.6s ease-out 0.15s both;
}
.chip-tag {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    color: #605850;
    letter-spacing: 0.1em;
}
.chip {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 100px;
    padding: 0.3rem 0.85rem;
    font-size: 0.76rem;
    color: #b5ac9f;
    font-family: 'DM Sans', sans-serif;
    transition: border-color 0.2s, color 0.2s, background 0.2s;
}
.chip:hover {
    border-color: rgba(255,140,50,0.4);
    color: #ff8c32;
    background: rgba(255,140,50,0.06);
}

/* ── Pipeline step cards ── */
.step-card {
    background: linear-gradient(160deg, rgba(255,255,255,0.04), rgba(255,255,255,0.015));
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 14px;
    padding: 1.4rem 1.7rem;
    margin-bottom: 1rem;
    position: relative;
    overflow: hidden;
    backdrop-filter: blur(10px);
    transition: border-color 0.35s, background 0.35s, transform 0.2s;
    animation: fadeUp 0.5s ease-out both;
}
.step-card.active {
    border-color: rgba(255,140,50,0.45);
    background: linear-gradient(160deg, rgba(255,140,50,0.08), rgba(255,140,50,0.02));
    transform: translateX(2px);
}
.step-card.done {
    border-color: rgba(80,200,120,0.3);
    background: linear-gradient(160deg, rgba(80,200,120,0.06), rgba(80,200,120,0.015));
}
.step-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 3px;
    border-radius: 14px 0 0 14px;
    background: rgba(255,255,255,0.06);
    transition: background 0.35s;
}
.step-card.active::before {
    background: linear-gradient(180deg, #ff8c32, #ff5a1a);
    box-shadow: 0 0 12px rgba(255,140,50,0.6);
}
.step-card.done::before   { background: #50c878; }

.step-header {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    margin-bottom: 0.3rem;
}
.step-num {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem;
    font-weight: 500;
    letter-spacing: 0.15em;
    color: #ff8c32;
    opacity: 0.75;
}
.step-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: #f0ebe0;
}
.step-status {
    margin-left: auto;
    font-family: 'DM Mono', monospace;
    font-size: 0.66rem;
    letter-spacing: 0.1em;
    display: flex;
    align-items: center;
    gap: 0.4rem;
}
.status-waiting  { color: #4a453f; }
.status-running  { color: #ff8c32; }
.status-running .spin-dot {
    width: 6px; height: 6px; border-radius: 50%;
    background: #ff8c32;
    animation: pulseGlow 1.3s infinite;
}
.status-done     { color: #50c878; }
.step-desc { font-size: 0.82rem; color: #78706690; color: #7d7568; margin-top: 0.35rem; }

/* ── Result panels ── */
.result-panel {
    background: rgba(255,255,255,0.025);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px;
    padding: 1.8rem 2rem;
    margin-top: 0.4rem;
}
.result-panel-title {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #ff8c32;
    margin-bottom: 1rem;
    padding-bottom: 0.7rem;
    border-bottom: 1px solid rgba(255,140,50,0.15);
}
.result-content {
    font-size: 0.9rem;
    line-height: 1.8;
    color: #cdc8bf;
    white-space: pre-wrap;
    font-family: 'DM Sans', sans-serif;
    max-height: 420px;
    overflow-y: auto;
}

/* ── Report & feedback panels ── */
.report-panel {
    background: linear-gradient(160deg, rgba(255,255,255,0.035), rgba(255,255,255,0.01));
    border: 1px solid rgba(255,140,50,0.22);
    border-radius: 18px;
    padding: 2.2rem 2.6rem;
    margin-top: 0.4rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 10px 40px rgba(0,0,0,0.3);
    animation: fadeUp 0.5s ease-out both;
}
.feedback-panel {
    background: linear-gradient(160deg, rgba(255,255,255,0.035), rgba(255,255,255,0.01));
    border: 1px solid rgba(80,200,120,0.22);
    border-radius: 18px;
    padding: 2.2rem 2.6rem;
    margin-top: 0.4rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 10px 40px rgba(0,0,0,0.3);
    animation: fadeUp 0.5s ease-out both;
}
.panel-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
    padding-bottom: 0.7rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.panel-label.orange {
    color: #ff8c32;
    border-bottom: 1px solid rgba(255,140,50,0.15);
}
.panel-label.green {
    color: #50c878;
    border-bottom: 1px solid rgba(80,200,120,0.15);
}

/* Markdown content rendered inside panels via st.markdown */
.report-panel h1, .report-panel h2, .report-panel h3,
.feedback-panel h1, .feedback-panel h2, .feedback-panel h3 {
    font-family: 'Syne', sans-serif !important;
    color: #f0ebe0 !important;
}
.report-panel p, .report-panel li,
.feedback-panel p, .feedback-panel li {
    color: #cdc8bf !important;
    line-height: 1.75;
}

/* ── Progress / spinner ── */
.stSpinner > div { color: #ff8c32 !important; }

/* ── Tabs (for results) ── */
.stTabs {
    background: transparent;
}
.stTabs button[role="tab"] {
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #706860;
    background: transparent;
    border-radius: 8px 8px 0 0;
    padding: 0.6rem 1.1rem;
}
.stTabs button[role="tab"][aria-selected="true"] {
    color: #ff8c32 !important;
}

/* ── Download button ── */
.stDownloadButton > button {
    background: transparent !important;
    color: #ff8c32 !important;
    border: 1px solid rgba(255,140,50,0.4) !important;
    border-radius: 10px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.78rem !important;
    letter-spacing: 0.08em !important;
    padding: 0.55rem 1.4rem !important;
    transition: all 0.2s !important;
}
.stDownloadButton > button:hover {
    background: rgba(255,140,50,0.08) !important;
    border-color: #ff8c32 !important;
}

/* ── Expander ── */
details summary {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
    color: #a09890 !important;
    letter-spacing: 0.1em !important;
    cursor: pointer;
}
.streamlit-expanderHeader {
    background: rgba(255,255,255,0.03) !important;
    border-radius: 10px !important;
}

/* ── Section heading ── */
.section-heading {
    font-family: 'Syne', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: #f0ebe0;
    margin: 0 0 1.1rem;
    display: flex;
    align-items: center;
    gap: 0.6rem;
}
.section-heading::before {
    content: '';
    width: 4px; height: 1.1rem;
    background: linear-gradient(180deg, #ff8c32, #ff5a1a);
    border-radius: 2px;
}

/* ── Toast-style notice ── */
.notice {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    color: #504a44;
    text-align: center;
    margin-top: 3.5rem;
    letter-spacing: 0.08em;
}
</style>
""",
    unsafe_allow_html=True,
)


# ── Helper: render a step card ────────────────────────────────────────────────
def step_card(num: str, title: str, state: str, desc: str = "", delay: float = 0.0):
    status_map = {
        "waiting": ("<span>WAITING</span>", "status-waiting"),
        "running": (
            '<span class="spin-dot"></span><span>RUNNING</span>',
            "status-running",
        ),
        "done": ("<span>✓ DONE</span>", "status-done"),
    }
    label, cls = status_map.get(state, ("", ""))
    card_cls = {"running": "active", "done": "done"}.get(state, "")
    st.markdown(
        f"""
    <div class="step-card {card_cls}" style="animation-delay:{delay}s">
        <div class="step-header">
            <span class="step-num">{num}</span>
            <span class="step-title">{title}</span>
            <span class="step-status {cls}">{label}</span>
        </div>
        {"<div class='step-desc'>"+desc+"</div>" if desc else ""}
    </div>
    """,
        unsafe_allow_html=True,
    )


# ── Session state init ────────────────────────────────────────────────────────
for key in ("results", "running", "done"):
    if key not in st.session_state:
        st.session_state[key] = {} if key == "results" else False


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown(
    """
<div class="hero">
    <div class="hero-eyebrow"><span class="dot"></span>Multi-Agent AI System</div>
    <h1>Research<span>Mind</span></h1>
    <p class="hero-sub">
        Four specialized AI agents collaborate — searching, scraping, writing,
        and critiquing — to deliver a polished research report on any topic.
    </p>
    <div class="metrics-strip">
        <div class="metric-item"><div class="metric-num">4</div><div class="metric-label">Agents</div></div>
        <div class="metric-item"><div class="metric-num">100%</div><div class="metric-label">Automated</div></div>
        <div class="metric-item"><div class="metric-num">&lt;2min</div><div class="metric-label">Avg. Runtime</div></div>
    </div>
</div>
<div class="divider"></div>
""",
    unsafe_allow_html=True,
)


# ── Layout: input left, pipeline right ───────────────────────────────────────
col_input, col_spacer, col_pipeline = st.columns([5, 0.5, 4])

with col_input:
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Quantum computing breakthroughs in 2025",
        key="topic_input",
        label_visibility="visible",
    )
    run_btn = st.button("⚡  Run Research Pipeline", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # Example chips
    examples = ["LLM agents 2025", "CRISPR gene editing", "Fusion energy progress"]
    chips_html = '<div class="chip-row"><span class="chip-tag">TRY →</span>'
    for ex in examples:
        chips_html += f'<span class="chip">{ex}</span>'
    chips_html += "</div>"
    st.markdown(chips_html, unsafe_allow_html=True)

with col_pipeline:
    st.markdown('<div class="section-heading">Pipeline</div>', unsafe_allow_html=True)

    r = st.session_state.results

    def s(step):
        steps = ["search", "reader", "writer", "critic"]
        if step in r:
            return "done"
        if st.session_state.running:
            for k in steps:
                if k not in r:
                    return "running" if k == step else "waiting"
        return "waiting"

    step_card("01", "Search Agent", s("search"), "Gathers recent web information", 0.0)
    step_card(
        "02", "Reader Agent", s("reader"), "Scrapes & extracts deep content", 0.05
    )
    step_card("03", "Writer Chain", s("writer"), "Drafts the full research report", 0.1)
    step_card("04", "Critic Chain", s("critic"), "Reviews & scores the report", 0.15)


# ── Run pipeline ──────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        st.session_state.results = {}
        st.session_state.running = True
        st.session_state.done = False
        st.rerun()

if st.session_state.running and not st.session_state.done:
    results = {}
    topic_val = st.session_state.topic_input

    # ── Step 1: Search ──
    with st.spinner("🔍  Search Agent is working…"):
        search_agent = build_search_agent()
        sr = search_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        f"Find recent, reliable and detailed information about: {topic_val}",
                    )
                ]
            }
        )
        results["search"] = sr["messages"][-1].content
        st.session_state.results = dict(results)

    # ── Step 2: Reader ──
    with st.spinner("📄  Reader Agent is scraping top resources…"):
        reader_agent = build_reader_agent()
        rr = reader_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        f"Based on the following search results about '{topic_val}', "
                        f"pick the most relevant URL and scrape it for deeper content.\n\n"
                        f"Search Results:\n{results['search'][:800]}",
                    )
                ]
            }
        )
        results["reader"] = rr["messages"][-1].content
        st.session_state.results = dict(results)

    # ── Step 3: Writer ──
    with st.spinner("✍️  Writer is drafting the report…"):
        research_combined = (
            f"SEARCH RESULTS:\n{results['search']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{results['reader']}"
        )
        results["writer"] = writer_chain.invoke(
            {"topic": topic_val, "research": research_combined}
        )
        st.session_state.results = dict(results)

    # ── Step 4: Critic ──
    with st.spinner("🧐  Critic is reviewing the report…"):
        results["critic"] = critic_chain.invoke({"report": results["writer"]})
        st.session_state.results = dict(results)

    st.session_state.running = False
    st.session_state.done = True
    st.rerun()


# ── Results display ───────────────────────────────────────────────────────────
r = st.session_state.results

if r:
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Results</div>', unsafe_allow_html=True)

    tab_labels = []
    if "writer" in r:
        tab_labels.append("📝 Report")
    if "critic" in r:
        tab_labels.append("🧐 Critique")
    if "search" in r:
        tab_labels.append("🔍 Search (raw)")
    if "reader" in r:
        tab_labels.append("📄 Scraped (raw)")

    tabs = st.tabs(tab_labels)
    tab_idx = 0

    if "writer" in r:
        with tabs[tab_idx]:
            st.markdown('<div class="report-panel">', unsafe_allow_html=True)
            st.markdown(r["writer"])
            st.markdown("</div>", unsafe_allow_html=True)
            st.download_button(
                label="⬇  Download Report (.md)",
                data=r["writer"],
                file_name=f"research_report_{int(time.time())}.md",
                mime="text/markdown",
            )
        tab_idx += 1

    if "critic" in r:
        with tabs[tab_idx]:
            st.markdown('<div class="feedback-panel">', unsafe_allow_html=True)
            st.markdown(r["critic"])
            st.markdown("</div>", unsafe_allow_html=True)
        tab_idx += 1

    if "search" in r:
        with tabs[tab_idx]:
            st.markdown(
                f'<div class="result-panel"><div class="result-panel-title">Search Agent Output</div>'
                f'<div class="result-content">{r["search"]}</div></div>',
                unsafe_allow_html=True,
            )
        tab_idx += 1

    if "reader" in r:
        with tabs[tab_idx]:
            st.markdown(
                f'<div class="result-panel"><div class="result-panel-title">Reader Agent Output</div>'
                f'<div class="result-content">{r["reader"]}</div></div>',
                unsafe_allow_html=True,
            )
        tab_idx += 1


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(
    """
<div class="notice">
    ResearchMind · Powered by LangChain multi-agent pipeline · Built with Streamlit
</div>
""",
    unsafe_allow_html=True,
)
