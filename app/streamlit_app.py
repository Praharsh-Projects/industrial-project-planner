from datetime import date

import pandas as pd
import plotly.express as px
import streamlit as st

from app.planner import Task, build_schedule, overall_duration, risk_level


st.set_page_config(page_title="Industrial Project Planner", layout="wide")
st.title("Industrial Project Planner")
st.caption("A simple planning dashboard for industrial project coordination and milestone tracking.")

project_name = st.text_input("Project name", value="Steel hall extension")
start_date = st.date_input("Project start date", value=date(2026, 4, 1))
progress = st.slider("Overall progress (%)", 0, 100, 35)
blockers = st.number_input("Open blockers", min_value=0, max_value=10, value=1)

tasks = [
    Task("Concept review", 5),
    Task("Design freeze", 7, ["Concept review"]),
    Task("Procurement", 12, ["Design freeze"]),
    Task("Fabrication", 18, ["Procurement"]),
    Task("Site assembly", 10, ["Fabrication"]),
    Task("Commissioning", 4, ["Site assembly"]),
]

schedule = build_schedule(start_date, tasks)
df = pd.DataFrame(schedule)

st.subheader("Status summary")
metric1, metric2, metric3 = st.columns(3)
metric1.metric("Project", project_name)
metric2.metric("Planned duration", f"{overall_duration(schedule)} days")
metric3.metric("Risk level", risk_level(progress, blockers))

st.subheader("Milestone plan")
st.dataframe(df, use_container_width=True, hide_index=True)

timeline = px.timeline(df, x_start="start", x_end="finish", y="task", title="Planned schedule")
timeline.update_yaxes(autorange="reversed")
st.plotly_chart(timeline, use_container_width=True)

st.subheader("Management notes")
st.markdown(
    "- The schedule is deterministic and easy to read for planning discussions.\n"
    "- Tasks are linked by simple dependencies so the plan can be explained quickly.\n"
    "- Risk scoring is intentionally lightweight and intended for status review, not formal control."
)
