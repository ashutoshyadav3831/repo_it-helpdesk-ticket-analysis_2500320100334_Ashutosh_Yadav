"""
P9 - KPIs + 4 charts from data/clean/tickets_clean.csv.
KPIs use the exact definitions in P1/SRS. Assumption (SRS): calendar hours,
weekends count; open/invalid tickets excluded from resolution averages.
Outputs: reports/kpis.json, visualizations/*.png
"""
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data/clean/tickets_clean.csv", parse_dates=["created_date"])
closed = df[df.resolution_hours.notna()]

kpis = {
    "total_tickets": int(len(df)),
    "closed_tickets": int(len(closed)),
    "open_backlog": int(df.open_flag.sum()),
    "avg_resolution_hours": round(float(closed.resolution_hours.mean()), 2),
    "median_resolution_hours": round(float(closed.resolution_hours.median()), 2),
    "sla_breach_pct": round(float(100 * closed.sla_breached.mean()), 2),
    "sla_breaches": int(closed.sla_breached.sum()),
    "reopen_rate_pct": round(float(100 * df.reopened_flag.mean()), 2),
    "weekend_tickets": int(df.weekend_flag.sum()),
    "avg_satisfaction": round(float(df.satisfaction_score.mean()), 2),
    "valid_timestamp_pct_closed": round(float(100 * df[df.closed_date.notna()]
                                              .valid_timestamp_flag.mean()), 2),
}
by_cat = closed.groupby("category").agg(
    tickets=("ticket_id", "count"), breaches=("sla_breached", "sum"),
    breach_pct=("sla_breached", lambda s: round(100 * s.mean(), 2)),
    avg_hours=("resolution_hours", lambda s: round(s.mean(), 2))).sort_values("breaches", ascending=False)
by_team = closed.groupby("team").agg(
    tickets=("ticket_id", "count"), breaches=("sla_breached", "sum"),
    breach_pct=("sla_breached", lambda s: round(100 * s.mean(), 2))).sort_values("breaches", ascending=False)
by_priority = closed.groupby("priority").agg(
    tickets=("ticket_id", "count"),
    breach_pct=("sla_breached", lambda s: round(100 * s.mean(), 2)),
    avg_hours=("resolution_hours", lambda s: round(s.mean(), 2)))
kpis["top3_breach_categories"] = by_cat.head(3).reset_index().to_dict("records")
kpis["top3_breach_teams"] = by_team.head(3).reset_index().to_dict("records")
kpis["by_priority"] = by_priority.reset_index().to_dict("records")
kpis["by_category"] = by_cat.reset_index().to_dict("records")
(ROOT / "reports/kpis.json").write_text(json.dumps(kpis, indent=2))
print(json.dumps(kpis, indent=2))

CH = ROOT / "visualizations"; CH.mkdir(parents=True, exist_ok=True)
def save(fig, name): fig.tight_layout(); fig.savefig(CH / name, dpi=150); plt.close(fig)

monthly = df.groupby("created_month").size()
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(monthly.index, monthly.values, marker="o"); ax.set_title("Tickets created per month (2025)")
ax.set_xlabel("Month"); ax.set_ylabel("Tickets"); plt.setp(ax.get_xticklabels(), rotation=45)
save(fig, "01_monthly_trend.png")

region = df.groupby("region").size().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 4)); region.plot.bar(ax=ax)
ax.set_title("Tickets by region"); ax.set_xlabel("Region"); ax.set_ylabel("Tickets")
save(fig, "02_by_region.png")

cat = df.groupby("category").size().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(9, 4)); cat.plot.bar(ax=ax)
ax.set_title("Tickets by category"); ax.set_xlabel("Category"); ax.set_ylabel("Tickets")
plt.setp(ax.get_xticklabels(), rotation=30, ha="right"); save(fig, "03_by_category.png")

fig, ax = plt.subplots(figsize=(9, 4))
by_cat.sort_values("breach_pct").breach_pct.plot.barh(ax=ax, color="crimson")
ax.set_title("Problem area: SLA breach % by category"); ax.set_xlabel("SLA breach %")
save(fig, "04_sla_breach_by_category.png")
print("Charts saved to", CH)
