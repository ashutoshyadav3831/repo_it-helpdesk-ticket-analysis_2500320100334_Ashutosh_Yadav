# P14 — Excel Route (Power Query + Pivots + Dashboard)

The finished workbook is `excel/IT_HelpDesk_Workbook.xlsx` (Clean_Data,
Dashboard with live formulas, pivot-style summary sheets, and the
20-ticket verification sheet required by FR11/NFR1).

To rebuild it yourself:
1. **Data → Get Data → From Text/CSV** → `data/raw/tickets_raw.csv` →
   Transform Data (Power Query).
2. Power Query: select ticket_id → **Remove Rows → Remove Duplicates**;
   select text columns → **Transform → Format → Trim**, then Capitalize Each
   Word (fix `Access/Account` and `HR` manually); replace `Urgent` with
   `High`; fill blank department/team with `Unknown`; add custom columns
   Resolution Hours `= ([closed_date]-[created_date])*24`, SLA Target via
   conditional column on priority, Breach flag, Weekend flag.
3. **Close & Load** → Insert → PivotTable: Category × count & average
   resolution; Priority × breach %; Month × volume. Add slicers for
   priority, category, team, month (PivotTable Analyze → Insert Slicer).
4. Dashboard sheet: KPI cells with formulas, e.g.
   `=COUNTA(Clean_Data!A:A)-1`, `=AVERAGE(Clean_Data!resolution_hours)`,
   `=SUM(Clean_Data!sla_breached)/COUNT(Clean_Data!sla_breached)`.
5. Cross-check totals: pivot grand total must equal `COUNTA` total;
   breach count from pivot must equal `SUM(sla_breached)`; both must match
   Python `reports/kpis.json` (NFR3).
