"""
P8 - Build SQLite star schema from sql/schema.sql, load cleaned CSV,
run every query in sql/queries.sql, save each result to reports/sql_results/.
Also exports dim_*.csv / fact_tickets.csv to data/clean/ for Power BI (P12).
Oracle differences: VARCHAR2/NUMBER types, no PRAGMA, TO_DATE for dates,
LAG works the same; see diagrams/ER_Diagram_Description.md.
"""
import sqlite3
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data/clean/tickets_clean.csv", parse_dates=["created_date", "closed_date"])

def dim(col, key):
    d = pd.DataFrame({col: sorted(df[col].dropna().unique())})
    d.insert(0, key, range(1, len(d) + 1))
    return d

dim_date = (df.assign(date_key=df.created_date.dt.strftime("%Y%m%d").astype(int),
                      full_date=df.created_date.dt.date.astype(str),
                      month=df.created_month, weekday=df.created_weekday)
              [["date_key", "full_date", "month", "weekday", "weekend_flag"]]
              .drop_duplicates().sort_values("date_key"))
dims = {"dim_date": dim_date,
        "dim_category": dim("category", "category_key")[["category_key", "category"]]
                        .assign(subcategory=""),  # subcategory kept on fact extract below
        "dim_team": dim("team", "team_key"),
        "dim_priority": dim("priority", "priority_key")
                        .merge(df[["priority", "sla_target_hours"]].drop_duplicates(), on="priority"),
        "dim_department": dim("department", "department_key"),
        "dim_region": dim("region", "region_key")}
fact = df.copy()
for name, d in dims.items():
    if name == "dim_date":
        fact["date_key"] = fact.created_date.dt.strftime("%Y%m%d").astype(int)
    else:
        col = name.replace("dim_", ""); key = col + "_key"
        fact = fact.merge(d[[key, col]], on=col, how="left")
fact_cols = ["ticket_id", "date_key", "category_key", "team_key", "priority_key",
             "department_key", "region_key", "status", "channel", "agent_id",
             "resolution_hours", "sla_breached", "reopen_count", "reopened_flag",
             "open_flag", "satisfaction_score"]
fact = fact[fact_cols]

db = ROOT / "data/helpdesk.db"
if db.exists(): db.unlink()
con = sqlite3.connect(db)
con.executescript((ROOT / "sql/schema.sql").read_text())
for name, d in dims.items():
    d.to_sql(name, con, if_exists="append", index=False)
    d.to_csv(ROOT / f"data/clean/{name}.csv", index=False)
fact.to_sql("fact_tickets", con, if_exists="append", index=False)
fact.to_csv(ROOT / "data/clean/fact_tickets.csv", index=False)

queries = [q.strip() for q in (ROOT / "sql/queries.sql").read_text().split(";")
           if "SELECT" in q.upper()]
for i, q in enumerate(queries, 1):
    res = pd.read_sql(q, con)
    res.to_csv(ROOT / f"reports/sql_results/query_{i}.csv", index=False)
    print(f"\n--- Query {i} ---\n{res.to_string(index=False)}")
con.close()
print(f"\nLoaded {len(fact)} fact rows into {db}")
