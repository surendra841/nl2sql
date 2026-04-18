import pandas as pd
import plotly.express as px
import streamlit as st

def render_chart(df: pd.DataFrame, route_info: dict) -> None:
    if df.empty or len(df.columns) < 2:
        st.info("No chart available for this result.")
        return

    x_col = df.columns[0]
    numeric_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]

    if not numeric_cols:
        st.info("No numeric column available for chart rendering.")
        return

    y_col = numeric_cols[0]
    pref = route_info.get("chart_preference", "bar")

    try:
        if pref == "line":
            fig = px.line(df, x=x_col, y=y_col, markers=True)
        elif pref == "pie" and len(df) <= 12:
            fig = px.pie(df, names=x_col, values=y_col)
        else:
            fig = px.bar(df, x=x_col, y=y_col)
        fig.update_layout(margin=dict(l=20, r=20, t=50, b=20), height=460)
        st.plotly_chart(fig, use_container_width=True)
    except Exception:
        st.info("Could not render chart for this result shape.")