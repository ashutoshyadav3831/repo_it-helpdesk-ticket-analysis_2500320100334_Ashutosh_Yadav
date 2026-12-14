"""P11 - Streamlit dashboard. Run: streamlit run app.py"""
import pandas as pd
import streamlit as st
from pathlib import Path

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="IT Help-Desk Ticket Analysis", layout="wide")
st.title("IT Help-Desk Ticket Analysis — Operations")
st.caption("Data source: data/clean/tickets_clean.csv (synthetic dataset, 2025)")

df = pd.read_csv(ROOT / "data/clean/tickets_clean.csv", parse_dates=["created_date"])
with st.sidebar:
    st.header("Filters")
    priority = st.multiselect("Priority", sorted(df.priority.unique()), default=sorted(df.priority.unique()))
    category = st.multiselect("Category", sorted(df.category.unique()), default=sorted(df.category.unique()))
    team = st.multiselect("Team", sorted(df.team.unique()), default=sorted(df.team.unique()))
    month = st.multiselect("Month", sorted(df.created_month.unique()), default=sorted(df.created_month.unique()))
f = df[df.priority.isin(priority) & df.category.isin(category)
       & df.team.isin(team) & df.created_month.isin(month)]
closed = f[f.resolution_hours.notna()]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total tickets", f"{len(f):,}")
c2.metric("Avg resolution (hrs)", f"{closed.resolution_hours.mean():.2f}" if len(closed) else "—")
c3.metric("SLA breach %", f"{100*closed.sla_breached.mean():.2f}%" if len(closed) else "—")
c4.metric("Reopen rate %", f"{100*f.reopened_flag.mean():.2f}%" if len(f) else "—")
c5.metric("Open backlog", f"{int(f.open_flag.sum()):,}")

st.subheader("Tickets per month")
st.line_chart(f.groupby("created_month").size())
st.subheader("Tickets by category")
st.bar_chart(f.groupby("category").size())
st.subheader("SLA breach % by category")
st.bar_chart(closed.groupby("category").sla_breached.mean().mul(100))
st.subheader("Tickets (drill-down)")
st.dataframe(f[["ticket_id", "created_date", "priority", "category", "team",
                "status", "resolution_hours", "sla_breached"]], use_container_width=True)
