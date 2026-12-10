import os
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Attendance & Engagement Agent", layout="wide")
st.title("Multimodal Attendance & Engagement Agent")
st.caption("Offline, privacy-preserving classroom intelligence")

if not os.path.exists("engagement_log.csv"):
    st.warning("No data yet. Run agent.py first.")
    st.stop()

eng = pd.read_csv("engagement_log.csv")
if eng.empty:
    st.warning("engagement_log.csv is empty. Run agent.py for 40+ seconds.")
    st.stop()

# Attendance
st.header("Attendance")
if os.path.exists("attendance_log.csv"):
    att = pd.read_csv("attendance_log.csv")
    present = round(100 * (att["status"] == "PRESENT").mean())
    c1, c2 = st.columns(2)
    c1.metric("Presence", f"{present}%")
    c2.metric("Status", "PRESENT" if present >= 50 else "ABSENT")
    st.dataframe(att.tail(10), use_container_width=True)
else:
    st.info("Run vision.py to generate attendance_log.csv")

# Engagement
st.header("Engagement")
c1, c2, c3 = st.columns(3)
c1.metric("Avg attention", f"{round(eng['attention'].mean())}%")
c2.metric("Avg participation", f"{round(eng['participation'].mean())}%")
c3.metric("Avg engagement", f"{round(eng['engagement'].mean())}%")
st.line_chart(eng.set_index("time")[["attention", "participation", "engagement"]])

# Suggestions
st.header("Teaching suggestions")
for s in eng["suggestion"].unique():
    st.write(f"- {s}")

if os.path.exists("session_report.txt"):
    with st.expander("Full session report"):
        st.text(open("session_report.txt", encoding="utf-8").read())