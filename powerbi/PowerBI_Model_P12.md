# P12 — Power BI Model and DAX Measures

## P12 — Load and model
1. Power BI Desktop → **Get Data → Text/CSV** → load from `data/clean/`:
   `fact_tickets.csv`, `dim_date.csv`, `dim_category.csv`, `dim_team.csv`,
   `dim_priority.csv`, `dim_department.csv`, `dim_region.csv`.
2. **Model view**: drag each `*_key` in fact_tickets onto the same key in its
   dimension (many-to-one, single direction dimension → fact).
3. Select dim_date → **Table tools → Mark as date table** → choose `full_date`
   (convert it to Date type first in Power Query if needed).
4. Hide the `*_key` columns in fact_tickets (right-click → Hide in report view).

## DAX measures (Modeling → New measure, one by one)
```dax
Total Tickets = COUNTROWS(fact_tickets)
Closed Tickets = CALCULATE([Total Tickets], NOT ISBLANK(fact_tickets[resolution_hours]))
Avg Resolution Hours = AVERAGE(fact_tickets[resolution_hours])
SLA Breaches = SUM(fact_tickets[sla_breached])
SLA Breach % = DIVIDE([SLA Breaches], [Closed Tickets])
Reopen Rate % = AVERAGE(fact_tickets[reopened_flag])
Open Backlog = SUM(fact_tickets[open_flag])
Avg Satisfaction = AVERAGE(fact_tickets[satisfaction_score])
```
Each measure mirrors the P1 KPI definition; format the three % measures as
Percentage with 2 decimals. Expected values: Total 12,000 · Avg resolution
28.15 hrs · SLA breach 27.20% · Reopen 10.17% · Backlog 902.

