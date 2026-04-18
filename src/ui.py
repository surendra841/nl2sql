import streamlit as st

def inject_css():
    st.markdown("""
    <style>
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
        max-width: 1400px;
    }

    .hero-wrap {
        border: 1px solid rgba(255,255,255,0.08);
        background: linear-gradient(135deg, rgba(17,24,39,0.98), rgba(31,41,55,0.95));
        border-radius: 22px;
        padding: 24px 26px 18px 26px;
        margin-bottom: 18px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.18);
    }

    .hero-title {
        font-size: 2.25rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        margin-bottom: 0.35rem;
    }

    .hero-sub {
        color: #c6ccd8;
        font-size: 1rem;
        margin-bottom: 0.2rem;
    }

    .pill-row {
        margin-top: 12px;
        margin-bottom: 2px;
    }

    .pill {
        display: inline-block;
        padding: 6px 12px;
        margin-right: 8px;
        margin-bottom: 8px;
        border-radius: 999px;
        background: rgba(255,255,255,0.08);
        border: 1px solid rgba(255,255,255,0.08);
        font-size: 0.84rem;
        color: #e8ecf3;
    }

    .info-card {
        border: 1px solid rgba(255,255,255,0.08);
        background: rgba(255,255,255,0.025);
        border-radius: 18px;
        padding: 16px 18px;
        margin-bottom: 14px;
    }

    .info-title {
        font-weight: 700;
        margin-bottom: 8px;
    }

    .muted {
        color: #a9b1bd;
        font-size: 0.95rem;
    }

    .small-cap {
        color: #9aa3b2;
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }

    div[data-testid="stMetric"] {
        border: 1px solid rgba(255,255,255,0.08);
        background: rgba(255,255,255,0.025);
        padding: 10px 12px;
        border-radius: 14px;
    }
    </style>
    """, unsafe_allow_html=True)

def render_hero():
    st.markdown("""
    <div class="hero-wrap">
        <div class="hero-title">Autonomous NL2SQL & Analytics Engine</div>
        <div class="hero-sub">Natural language analytics with guarded SQL generation, self-correction, and business-ready insights.</div>
        <div class="pill-row">
            <span class="pill">Multi-Agent Flow</span>
            <span class="pill">SQL Guardrails</span>
            <span class="pill">Self-Correction Loop</span>
            <span class="pill">BI Visualization</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_overview():
    st.markdown("""
    <div class="info-card">
        <div class="small-cap">Overview</div>
        <div class="info-title">Ask business questions in plain English</div>
        <div class="muted">
            The system routes intent, generates PostgreSQL, reviews it, validates it through SQL guardrails,
            retries on failure, executes against Supabase, and returns both chart and business explanation.
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_sidebar_examples():
    st.sidebar.markdown("**Example prompts**")
    examples = [
        "Top 10 customers by total revenue",
        "Monthly sales trend",
        "Revenue by category",
        "Delivered vs shipped orders count",
        "Top payment methods by order count",
        "Average revenue by customer segment",
    ]
    for ex in examples:
        st.sidebar.caption(f"• {ex}")