import streamlit as st
import pandas as pd

from src.config import APP_TITLE
from src.db import get_sidebar_metrics
from src.ui import inject_css, render_hero, render_overview, render_sidebar_examples
from src.agents.router import route_question
from src.agents.sql_generator import generate_sql
from src.agents.sql_reviewer import review_sql
from src.agents.insight_generator import generate_insight
from src.services.executor import execute_with_retries
from src.services.chart_service import render_chart

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="📊",
    layout="wide",
)

inject_css()

if "history" not in st.session_state:
    st.session_state.history = []

# -------- SIDEBAR --------
st.sidebar.title("Portfolio Dashboard")
st.sidebar.markdown("**Built by Surendra**")
st.sidebar.caption("NL2SQL • BI Analytics • Recruiter Showcase")

try:
    metrics = get_sidebar_metrics()
    st.sidebar.metric("Orders", f"{metrics['orders']:,}")
    st.sidebar.metric("Customers", f"{metrics['customers']:,}")
    st.sidebar.metric("Products", f"{metrics['products']:,}")
    st.sidebar.metric("Total Revenue", f"${metrics['revenue']:,.2f}")
except Exception as e:
    st.sidebar.warning(f"Metrics unavailable: {e}")

st.sidebar.markdown("---")
render_sidebar_examples()
st.sidebar.markdown("---")
st.sidebar.caption("Built with Groq + Supabase + Streamlit")

# -------- MAIN --------
render_hero()

render_overview()

question = st.chat_input("Ask a business question...")

if question:
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Routing and generating SQL..."):
                route_info = route_question(question)
                draft_sql = generate_sql(question, route_info)
                reviewed_sql = review_sql(question, draft_sql)
                final_sql, df, attempts = execute_with_retries(question, reviewed_sql)

            st.markdown("### Query Summary")
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Intent", str(route_info.get("intent", "general")).title())
            c2.metric("Chart", str(route_info.get("chart_preference", "bar")).title())
            c3.metric("Rows", f"{len(df):,}")
            c4.metric("Corrections", max(0, len(attempts) - 1))

            tab1, tab2, tab3, tab4, tab5 = st.tabs(
                ["Results", "Visualization", "SQL", "Insight", "Debug Trail"]
            )

            with tab1:
                st.dataframe(df, use_container_width=True)
                csv_data = df.to_csv(index=False).encode("utf-8")
                st.download_button(
                    "Download results as CSV",
                    data=csv_data,
                    file_name="nl2sql_results.csv",
                    mime="text/csv",
                )

            with tab2:
                render_chart(df, route_info)

            with tab3:
                st.code(final_sql, language="sql")

            with tab4:
                if df.empty:
                    st.info("No rows returned for this question.")
                else:
                    st.markdown(generate_insight(question, df))

            with tab5:
                for idx, attempt in enumerate(attempts, start=1):
                    st.markdown(f"**Attempt {idx}**")
                    st.code(attempt, language="sql")

            st.session_state.history.insert(0, {
                "question": question,
                "sql": final_sql,
            })
            st.session_state.history = st.session_state.history[:8]

        except Exception as e:
            st.error(f"Request failed: {e}")

if st.session_state.history:
    st.markdown("### Recent Queries")
    for item in st.session_state.history:
        with st.expander(item["question"]):
            st.code(item["sql"], language="sql")

st.markdown("---")
st.caption("Built by Surendra")