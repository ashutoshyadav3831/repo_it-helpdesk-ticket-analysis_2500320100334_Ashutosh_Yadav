"""Build P5 data dictionary, P14 Excel workbook (+FR11 verification), P10 notebook."""
import pandas as pd
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data/clean/tickets_clean.csv", parse_dates=["created_date", "closed_date"])
HEAD = PatternFill("solid", fgColor="1F4E79"); HFONT = Font(color="FFFFFF", bold=True)

def style_header(ws):
    for c in ws[1]: c.fill, c.font = HEAD, HFONT
    ws.freeze_panes = "A2"

# ---------- P5 Data dictionary ----------
desc = {
 "ticket_id": ("Text", "Unique ticket ID", "TKT00001"),
 "created_date": ("Datetime", "When ticket was created", "2025-03-04 09:15"),
 "closed_date": ("Datetime", "When ticket was closed; empty = open", "2025-03-05 14:40"),
 "priority": ("Text", "Critical/High/Medium/Low", "High"),
 "category": ("Text", "Issue category", "Network"),
 "subcategory": ("Text", "Issue subcategory", "VPN"),
 "status": ("Text", "Open/Resolved/Closed", "Closed"),
 "team": ("Text", "Assigned support team", "Network Team"),
 "agent_id": ("Text", "Assigned agent", "AGT07"),
 "department": ("Text", "Requester department", "Engineering"),
 "region": ("Text", "Requester region", "North"),
 "channel": ("Text", "Portal/Email/Phone/Walk-in", "Portal"),
 "reopen_count": ("Number", "Times ticket was reopened", "1"),
 "satisfaction_score": ("Number", "User rating 1-5 (if given)", "4"),
 "open_flag": ("Derived 0/1", "1 if no close time (backlog)", "0"),
 "valid_timestamp_flag": ("Derived 0/1", "1 if closed after created", "1"),
 "resolution_hours": ("Derived number", "closed - created, calendar hours", "29.42"),
 "sla_target_hours": ("Derived number", "SLA target by priority", "8"),
 "sla_breached": ("Derived 0/1", "1 if resolution > SLA target", "1"),
 "reopened_flag": ("Derived 0/1", "1 if reopen_count >= 1", "0"),
 "weekend_flag": ("Derived 0/1", "1 if created Sat/Sun", "0"),
 "created_month": ("Derived text", "YYYY-MM of creation", "2025-03"),
 "created_weekday": ("Derived text", "Day name of creation", "Tuesday"),
}
dd = pd.DataFrame([{"table": "tickets_clean", "column": c, "type": t,
                    "description": d, "example": e}
                   for c, (t, d, e) in desc.items()])
dd.to_excel(ROOT / "docs/Data_Dictionary.xlsx", index=False)
print("Data dictionary:", len(dd), "columns")

# ---------- P14 Excel workbook ----------
wb = Workbook(); ws = wb.active; ws.title = "Clean_Data"
ws.append(list(df.columns))
for row in df.itertuples(index=False):
    ws.append([None if pd.isna(v) else v for v in row])
style_header(ws); ws.auto_filter.ref = ws.dimensions
col = {c: get_column_letter(i + 1) for i, c in enumerate(df.columns)}; n = len(df) + 1

dash = wb.create_sheet("Dashboard")
dash["A1"] = "IT Help-Desk Ticket Analysis — KPI Dashboard (live Excel formulas)"
dash["A1"].font = Font(bold=True, size=14)
kpi_rows = [
    ("Total tickets", f"=COUNTA(Clean_Data!{col['ticket_id']}2:{col['ticket_id']}{n})"),
    ("Open backlog", f"=SUM(Clean_Data!{col['open_flag']}2:{col['open_flag']}{n})"),
    ("Avg resolution hours", f"=ROUND(AVERAGE(Clean_Data!{col['resolution_hours']}2:{col['resolution_hours']}{n}),2)"),
    ("SLA breaches", f"=SUM(Clean_Data!{col['sla_breached']}2:{col['sla_breached']}{n})"),
    ("SLA breach %", f"=ROUND(SUM(Clean_Data!{col['sla_breached']}2:{col['sla_breached']}{n})/COUNT(Clean_Data!{col['sla_breached']}2:{col['sla_breached']}{n})*100,2)"),
    ("Reopen rate %", f"=ROUND(AVERAGE(Clean_Data!{col['reopened_flag']}2:{col['reopened_flag']}{n})*100,2)"),
    ("Weekend tickets", f"=SUM(Clean_Data!{col['weekend_flag']}2:{col['weekend_flag']}{n})"),
]
for i, (label, formula) in enumerate(kpi_rows, start=3):
    dash.cell(row=i, column=1, value=label).font = Font(bold=True)
    dash.cell(row=i, column=2, value=formula)
dash.column_dimensions["A"].width = 24
dash["A11"] = "Cross-check: these must match reports/kpis.json (Python) — NFR3."

for title, frame in [
    ("Pivot_Category", df.groupby("category").agg(
        tickets=("ticket_id", "count"), breaches=("sla_breached", "sum"),
        avg_hours=("resolution_hours", "mean")).round(2).reset_index()),
    ("Pivot_Priority", df.groupby("priority").agg(
        tickets=("ticket_id", "count"), breaches=("sla_breached", "sum"),
        avg_hours=("resolution_hours", "mean")).round(2).reset_index()),
    ("Pivot_Month", df.groupby("created_month").agg(
        tickets=("ticket_id", "count"), breaches=("sla_breached", "sum")).reset_index()),
    ("Pivot_Team_Backlog", df[df.open_flag == 1].groupby("team").size()
        .rename("open_backlog").reset_index()),
]:
    s = wb.create_sheet(title); s.append(list(frame.columns))
    for row in frame.itertuples(index=False): s.append(list(row))
    style_header(s)

# FR11: 20-ticket manual verification (Excel formulas vs Python values)
sample = df[df.resolution_hours.notna()].sample(20, random_state=7).sort_values("ticket_id")
ver = wb.create_sheet("Verification_20")
ver.append(["ticket_id", "created_date", "closed_date", "priority", "sla_target_hours",
            "excel_resolution_hours", "python_resolution_hours", "match",
            "excel_breached", "python_breached"])
for r, (_, t) in enumerate(sample.iterrows(), start=2):
    ver.append([t.ticket_id, t.created_date, t.closed_date, t.priority,
                int(t.sla_target_hours), f"=ROUND((C{r}-B{r})*24,2)",
                float(t.resolution_hours), f'=IF(F{r}=G{r},"MATCH","DIFF")',
                f"=IF(F{r}>E{r},1,0)", int(t.sla_breached)])
style_header(ver)
ver["A23"] = "Matches:"; ver["B23"] = '=COUNTIF(H2:H21,"MATCH")&" / 20"'
wb.save(ROOT / "excel/IT_HelpDesk_Workbook.xlsx")
print("Excel workbook saved")

# ---------- P10 Notebook ----------
nb = nbf.v4.new_notebook()
md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
nb.cells = [
 md("# IT Help-Desk Ticket Analysis — Operations\nBy Ashutosh Yadav (Roll no. 2500320100334). "
    "Synthetic 2025 ticket data; KPI definitions per P1/SRS (calendar hours, SLA Critical 4 / High 8 / Medium 24 / Low 72 hrs)."),
 md("## 1. Load cleaned data\nCleaning is done by `src/02_clean_data.py`; this notebook analyses its output."),
 code("import pandas as pd\ndf = pd.read_csv('../data/clean/tickets_clean.csv', parse_dates=['created_date','closed_date'])\nclosed = df[df.resolution_hours.notna()]\ndf.shape"),
 md("## 2. Headline KPIs (the 5 dashboard cards)"),
 code("print('Total tickets      :', len(df))\nprint('Avg resolution hrs :', round(closed.resolution_hours.mean(),2))\n"
      "print('SLA breach %       :', round(100*closed.sla_breached.mean(),2))\n"
      "print('Reopen rate %      :', round(100*df.reopened_flag.mean(),2))\n"
      "print('Open backlog       :', int(df.open_flag.sum()))"),
 md("## 3. Where do breaches happen? (by category and priority)"),
 code("closed.groupby('category').agg(tickets=('ticket_id','count'), breaches=('sla_breached','sum'),\n"
      "    breach_pct=('sla_breached', lambda s: round(100*s.mean(),2))).sort_values('breaches', ascending=False)"),
 code("closed.groupby('priority').agg(avg_hours=('resolution_hours','mean'),\n"
      "    breach_pct=('sla_breached', lambda s: round(100*s.mean(),2))).round(2)"),
 md("## 4. Trend, weekend effect and reopened tickets"),
 code("df.groupby('created_month').size()"),
 code("df.groupby('weekend_flag').agg(tickets=('ticket_id','count'),\n"
      "    avg_hours=('resolution_hours','mean'), breach_pct=('sla_breached', lambda s: round(100*s.mean(),2))).round(2)"),
 code("df.groupby('reopened_flag').agg(tickets=('ticket_id','count'),\n"
      "    avg_hours=('resolution_hours','mean')).round(2)"),
 md("## 5. Insights & recommendations\n"
    "1. **Network is the problem area** — highest breaches and breach % of any category; add Network Team capacity / root-cause Wi-Fi & VPN issues. Target: cut Network breach % by 10 percentage points.\n"
    "2. **Weekend tickets breach far more** than weekday tickets — add a weekend on-call rota for High/Critical tickets.\n"
    "3. **Reopened tickets take much longer** — add a resolution checklist / first-time-fix QA before closure.\n"
    "Exact numbers are printed by the cells above and in `reports/kpis.json`."),
]
nbf.write(nb, ROOT / "notebook/Analysis.ipynb")
print("Notebook written")
