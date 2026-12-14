"""P15 - Pipeline tests. Run: python tests/test_pipeline.py
Prints PASS/FAIL per test and saves reports/test_results.csv"""
import json, sqlite3
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data/clean/tickets_clean.csv")
kpis = json.loads((ROOT / "reports/kpis.json").read_text())
con = sqlite3.connect(ROOT / "data/helpdesk.db")
sql_total, sql_avg, sql_breach = con.execute(
    "SELECT COUNT(*), ROUND(AVG(resolution_hours),2), "
    "ROUND(100.0*SUM(sla_breached)/SUM(sla_breached IS NOT NULL),2) FROM fact_tickets").fetchone()
orphans = con.execute(
    "SELECT COUNT(*) FROM fact_tickets f LEFT JOIN dim_category c "
    "ON c.category_key=f.category_key WHERE c.category_key IS NULL").fetchone()[0]
con.close()

tests = [
    ("No duplicate ticket_id", df.ticket_id.is_unique),
    ("No missing required fields", df[["ticket_id", "created_date", "priority",
                                        "category", "status", "team"]].notna().all().all()),
    ("Priority values valid", set(df.priority) <= {"Critical", "High", "Medium", "Low"}),
    ("Resolution hours >= 0 where present", bool((df.resolution_hours.dropna() >= 0).all())),
    ("Satisfaction within 1-5", bool(df.satisfaction_score.dropna().between(1, 5).all())),
    ("Valid timestamps >= 99% of closed", kpis["valid_timestamp_pct_closed"] >= 99),
    ("Python total = SQL total", kpis["total_tickets"] == sql_total),
    ("Python avg resolution = SQL avg", abs(kpis["avg_resolution_hours"] - sql_avg) < 0.01),
    ("Python SLA breach % = SQL breach %", abs(kpis["sla_breach_pct"] - sql_breach) < 0.01),
    ("Every fact row has matching dimension row", orphans == 0),
]
rows = [{"test": name, "result": "PASS" if ok else "FAIL"} for name, ok in tests]
for r in rows: print(f"{r['result']}: {r['test']}")
pd.DataFrame(rows).to_csv(ROOT / "reports/test_results.csv", index=False)
assert all(r["result"] == "PASS" for r in rows), "Some tests failed"
print(f"\nAll {len(rows)} tests PASS")
