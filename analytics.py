import pandas as pd
import matplotlib.pyplot as plt

eng = pd.read_csv("engagement_log.csv")
if eng.empty:
    raise SystemExit("engagement_log.csv is empty. Run agent.py for 40+ seconds first.")

# ---------- attendance summary ----------
try:
    att = pd.read_csv("attendance_log.csv")
    present_pct = round(100 * (att["status"] == "PRESENT").mean())
except Exception:
    present_pct = None

# ---------- engagement analytics ----------
avg_att = round(eng["attention"].mean())
avg_part = round(eng["participation"].mean())
avg_eng = round(eng["engagement"].mean())
best = eng.loc[eng["engagement"].idxmax()]
worst = eng.loc[eng["engagement"].idxmin()]

half = max(len(eng) // 2, 1)
first = eng["engagement"][:half].mean()
second = eng["engagement"][half:].mean() if len(eng) > 1 else first
if second > first + 5:
    trend = "Improving"
elif second < first - 5:
    trend = "Declining"
else:
    trend = "Stable"

# ---------- recommendation engine ----------
recs = []
if avg_att < 50:
    recs.append("Attention was low overall: use shorter segments and visual aids.")
if avg_part < 25:
    recs.append("Participation was low: add polls, questions or group discussion.")
if trend == "Declining":
    recs.append("Engagement dropped over time: schedule a break or activity mid-session.")
if trend == "Improving":
    recs.append("Engagement improved: keep the activities that worked in the later part.")
if avg_eng >= 70:
    recs.append("Strong session overall: keep the same teaching style.")
if not recs:
    recs.append("Moderate session: add one interactive element to boost engagement.")

# ---------- report ----------
lines = [
    "=== SESSION REPORT ===",
    f"Presence (attendance): {present_pct}%" if present_pct is not None else "Presence: n/a",
    f"Average attention: {avg_att}%",
    f"Average participation: {avg_part}%",
    f"Average engagement: {avg_eng}%",
    f"Best moment: {best['time']} ({round(best['engagement'])}%)",
    f"Weakest moment: {worst['time']} ({round(worst['engagement'])}%)",
    f"Trend: {trend}",
    "",
    "Recommendations:",
] + [f"- {r}" for r in recs]

report = "\n".join(lines)
print(report)
with open("session_report.txt", "w", encoding="utf-8") as f:
    f.write(report)

# ---------- chart ----------
plt.figure(figsize=(8, 4))
plt.plot(eng["time"], eng["attention"], marker="o", label="Attention")
plt.plot(eng["time"], eng["participation"], marker="o", label="Participation")
plt.plot(eng["time"], eng["engagement"], marker="o", linewidth=3, label="Engagement")
plt.xticks(rotation=45)
plt.ylabel("Score (%)")
plt.title("Session Engagement Over Time")
plt.legend()
plt.tight_layout()
plt.savefig("engagement_chart.png")
print("Saved session_report.txt and engagement_chart.png")