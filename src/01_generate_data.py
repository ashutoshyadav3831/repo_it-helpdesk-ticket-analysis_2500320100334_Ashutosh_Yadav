"""
P4 - Generate a synthetic IT help-desk ticket dataset (fixed seed = reproducible).
Output: data/raw/tickets_raw.csv  (12,000 tickets, calendar year 2025)

SYNTHETIC data for a student project (per 01_Synopsis: "If a real dataset is
not found, I will generate a realistic sample dataset"). Not real company data.
Deliberate quality problems are injected at the end for P6 cleaning to fix/log:
duplicates, missing values, inconsistent case/spaces, invalid priority,
and closed_date before created_date.
"""
import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)
ROOT = Path(__file__).resolve().parents[1]
N = 12000

categories = {
    "Hardware": ["Laptop", "Desktop", "Monitor", "Keyboard/Mouse"],
    "Software": ["Application Crash", "Installation", "Update/Patch", "Licence"],
    "Network": ["Wi-Fi", "VPN", "LAN", "Slow Internet"],
    "Access/Account": ["Password Reset", "New Account", "Permission", "MFA"],
    "Email": ["Outlook Issue", "Mailbox Full", "Spam/Phishing"],
    "Printer": ["Paper Jam", "Driver", "Toner"],
    "Security": ["Antivirus Alert", "Suspicious Login", "Data Access"],
}
cat_team = {"Hardware": "Hardware Team", "Software": "L2 Support",
            "Network": "Network Team", "Access/Account": "L1 Support",
            "Email": "L1 Support", "Printer": "Hardware Team",
            "Security": "Security Team"}
departments = ["Engineering", "Operations", "Sales", "Finance", "HR", "Marketing"]
regions = ["North", "South", "East", "West", "Central"]
channels = ["Portal", "Email", "Phone", "Walk-in"]
priorities = ["Low", "Medium", "High", "Critical"]
cat_names, cat_p = list(categories), [0.22, 0.24, 0.18, 0.16, 0.08, 0.05, 0.07]

rows, start = [], pd.Timestamp("2025-01-01")
for i in range(1, N + 1):
    # Weekends get fewer tickets (rejection-sample weekend days 65% of time)
    while True:
        day = start + pd.Timedelta(days=int(rng.integers(0, 365)))
        if day.dayofweek < 5 or rng.random() < 0.35:
            break
    created = day + pd.Timedelta(hours=int(rng.integers(7, 21)),
                                 minutes=int(rng.integers(0, 60)))
    category = rng.choice(cat_names, p=cat_p)
    priority = rng.choice(priorities, p=[0.30, 0.42, 0.20, 0.08])
    reopen_count = int(rng.choice([0, 1, 2, 3], p=[0.90, 0.07, 0.02, 0.01]))
    base = {"Critical": 2, "High": 4.5, "Medium": 13, "Low": 38}[priority]
    factor = {"Network": 1.7, "Security": 1.5, "Hardware": 1.3}.get(category, 1.0)
    if created.dayofweek >= 5:
        factor *= 1.35                      # weekend tickets wait longer
    factor *= 1 + 0.45 * reopen_count       # reopened tickets take longer
    resolution = float(rng.lognormal(mean=np.log(base * factor), sigma=0.55))
    status = rng.choice(["Closed", "Resolved", "Open"], p=[0.72, 0.20, 0.08])
    closed = created + pd.Timedelta(hours=resolution) if status != "Open" else pd.NaT
    satisfaction = ""
    if status != "Open" and rng.random() < 0.75:
        sla = {"Critical": 4, "High": 8, "Medium": 24, "Low": 72}[priority]
        score = 5 - (resolution > sla) * int(rng.integers(1, 3)) - (reopen_count > 0)
        satisfaction = int(np.clip(score + rng.integers(-1, 2), 1, 5))
    rows.append({
        "ticket_id": f"TKT{i:05d}",
        "created_date": created.strftime("%Y-%m-%d %H:%M"),
        "closed_date": closed.strftime("%Y-%m-%d %H:%M") if pd.notna(closed) else "",
        "priority": priority, "category": category,
        "subcategory": rng.choice(categories[category]),
        "status": status, "team": cat_team[category],
        "agent_id": f"AGT{int(rng.integers(1, 16)):02d}",
        "department": rng.choice(departments, p=[0.28, 0.22, 0.16, 0.12, 0.10, 0.12]),
        "region": rng.choice(regions, p=[0.30, 0.24, 0.16, 0.20, 0.10]),
        "channel": rng.choice(channels, p=[0.45, 0.25, 0.20, 0.10]),
        "reopen_count": reopen_count,
        "satisfaction_score": satisfaction,
    })

df = pd.DataFrame(rows)
# ---- Inject data-quality problems (fixed + logged in P6) ----
df = pd.concat([df, df.sample(60, random_state=1)], ignore_index=True)  # duplicates
idx = rng.choice(df.index, 220, replace=False)
df.loc[idx[:50], "department"] = ""                                       # missing
df.loc[idx[50:80], "team"] = ""                                           # missing
df.loc[idx[80:150], "category"] = df.loc[idx[80:150], "category"].str.upper()
df.loc[idx[150:190], "region"] = " " + df.loc[idx[150:190], "region"] + " "
df.loc[idx[190:220], "priority"] = "Urgent"                               # invalid label
bad = df[df["closed_date"] != ""].sample(40, random_state=2).index        # close < create
df.loc[bad, "closed_date"] = (pd.to_datetime(df.loc[bad, "created_date"])
                              - pd.Timedelta(hours=5)).dt.strftime("%Y-%m-%d %H:%M")

out = ROOT / "data/raw/tickets_raw.csv"
df.to_csv(out, index=False)
print(f"Wrote {len(df)} raw rows (12,000 + 60 duplicates) to {out}")
