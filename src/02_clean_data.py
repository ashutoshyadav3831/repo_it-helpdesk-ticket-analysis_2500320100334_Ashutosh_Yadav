"""
P6 - Clean data/raw/tickets_raw.csv -> data/clean/tickets_clean.csv
Rules follow 02_SRS FR2-FR10. Every fix is counted in
reports/data_quality_log.csv (issue, rule_applied, rows_affected).
No row is silently dropped: duplicates are removed and logged; invalid
timestamps are flagged and excluded from averages, not deleted.
"""
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLA = {"Critical": 4, "High": 8, "Medium": 24, "Low": 72}   # calendar hours (SRS)
log = []
def record(issue, rule, n): log.append({"issue": issue, "rule_applied": rule, "rows_affected": int(n)})

df = pd.read_csv(ROOT / "data/raw/tickets_raw.csv", dtype=str, keep_default_na=False)
raw_rows = len(df)

# FR2: duplicate ticket IDs
dup = df.duplicated("ticket_id").sum()
df = df.drop_duplicates("ticket_id").copy()
record("Duplicate ticket_id", "Keep first occurrence, remove duplicates", dup)

# FR2: trim spaces + standardise case for text fields
for col in ["priority", "category", "subcategory", "status", "team",
            "department", "region", "channel"]:
    before = df[col].copy()
    df[col] = df[col].str.strip()
    if col in ("priority", "status", "region"):
        df[col] = df[col].str.title()
    record(f"Inconsistent text in {col}", "Trim spaces; standardise case",
           (before != df[col]).sum())
# Category title-casing would break 'Access/Account'/'Wi-Fi', so map explicitly
cat_map = {c.lower(): c for c in ["Hardware", "Software", "Network", "Access/Account",
                                  "Email", "Printer", "Security"]}
before = df["category"].copy()
df["category"] = df["category"].str.lower().map(cat_map).fillna(df["category"])
record("Category case variants", "Map to standard category spelling", (before != df["category"]).sum())

# Invalid priority label: 'Urgent' is not in the SRS list -> map to High (documented)
n = (df["priority"] == "Urgent").sum()
df.loc[df["priority"] == "Urgent", "priority"] = "High"
record("Invalid priority 'Urgent'", "Map to 'High' (nearest SRS priority)", n)

# Missing values: fill with 'Unknown' so rows stay visible in reports
for col in ["department", "team"]:
    n = (df[col] == "").sum()
    df.loc[df[col] == "", col] = "Unknown"
    record(f"Missing {col}", "Fill with 'Unknown'", n)

# Dates + derived fields (FR3-FR8)
df["created_date"] = pd.to_datetime(df["created_date"])
df["closed_date"] = pd.to_datetime(df["closed_date"], errors="coerce")
df["reopen_count"] = pd.to_numeric(df["reopen_count"]).astype(int)
df["satisfaction_score"] = pd.to_numeric(df["satisfaction_score"], errors="coerce")
df["open_flag"] = df["closed_date"].isna().astype(int)                       # FR3
df["valid_timestamp_flag"] = ((df["closed_date"].isna()) |
                              (df["closed_date"] > df["created_date"])).astype(int)
invalid = ((df["closed_date"].notna()) & (df["closed_date"] <= df["created_date"])).sum()
record("Closed date before created date (FR4)",
       "Flag invalid; exclude from resolution averages; keep row", invalid)
record("No close time / open backlog (FR3)",
       "Flag open; exclude from averages; count as backlog", df["open_flag"].sum())
df["resolution_hours"] = ((df["closed_date"] - df["created_date"])
                          .dt.total_seconds() / 3600).round(2)             # FR7
df.loc[df["valid_timestamp_flag"] == 0, "resolution_hours"] = pd.NA
df["sla_target_hours"] = df["priority"].map(SLA)                            # FR8
df["sla_breached"] = (df["resolution_hours"] > df["sla_target_hours"]).astype("Int64")
df.loc[df["resolution_hours"].isna(), "sla_breached"] = pd.NA
df["reopened_flag"] = (df["reopen_count"] >= 1).astype(int)                 # FR5
record("Reopened tickets (FR5)", "Flag reopen_count >= 1; keep final closure",
       df["reopened_flag"].sum())
df["weekend_flag"] = (df["created_date"].dt.dayofweek >= 5).astype(int)     # FR6
record("Weekend-created tickets (FR6)", "Flag Saturday/Sunday creation",
       df["weekend_flag"].sum())
df["created_month"] = df["created_date"].dt.strftime("%Y-%m")
df["created_weekday"] = df["created_date"].dt.day_name()

df = df.sort_values("ticket_id")
df.to_csv(ROOT / "data/clean/tickets_clean.csv", index=False)
pd.DataFrame(log).to_csv(ROOT / "reports/data_quality_log.csv", index=False)
closed = df[df["closed_date"].notna()]
valid_pct = 100 * (closed["valid_timestamp_flag"].mean())
print(f"Raw {raw_rows} -> clean {len(df)} rows | open backlog {df['open_flag'].sum()} "
      f"| valid timestamps among closed: {valid_pct:.2f}% (target >=99%)")
print(pd.DataFrame(log).to_string(index=False))
