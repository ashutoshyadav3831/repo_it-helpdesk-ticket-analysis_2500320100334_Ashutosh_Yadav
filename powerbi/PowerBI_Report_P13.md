# P13 — Power BI Report Layout (3 pages)

**Page 1 Overview:** 5 KPI cards (Total, Avg Resolution, SLA Breach %,
Reopen Rate, Open Backlog); line chart tickets by dim_date[month];
slicers: priority, category, team, month.
**Page 2 Category/Team:** bar tickets by category; bar SLA Breach % by
category (Network worst); bar open backlog by team; matrix category × priority.
**Page 3 Trends & Quality:** column tickets by weekday with weekend highlight;
bar breach % weekend vs weekday; reopened vs not-reopened avg resolution;
drill-through page "Ticket Detail" (right-click a category → Drill through)
showing a table of ticket_id, dates, priority, team, resolution, breach.
Formatting: one accent colour, data labels on, titles as questions
("Which category breaches SLA most?"), avoid red/green-only encoding.
Save as `powerbi/IT_HelpDesk_Dashboard.pbix`.
