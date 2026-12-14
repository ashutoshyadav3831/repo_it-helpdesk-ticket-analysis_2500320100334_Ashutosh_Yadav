-- Oracle views for the SLA dashboard (prescribed deliverable)
CREATE OR REPLACE VIEW vw_sla_by_category AS
SELECT c.category, COUNT(*) AS tickets,
       ROUND(AVG(f.resolution_hours),2) AS avg_resolution_hours,
       ROUND(100*AVG(f.sla_breached),2) AS sla_breach_pct
FROM fact_tickets f JOIN dim_category c ON c.category_key=f.category_key
WHERE f.resolution_hours IS NOT NULL
GROUP BY c.category;
CREATE OR REPLACE VIEW vw_sla_by_priority AS
SELECT p.priority, p.sla_target_hours, COUNT(*) AS tickets,
       ROUND(AVG(f.resolution_hours),2) AS avg_resolution_hours,
       ROUND(100*AVG(f.sla_breached),2) AS sla_breach_pct
FROM fact_tickets f JOIN dim_priority p ON p.priority_key=f.priority_key
WHERE f.resolution_hours IS NOT NULL
GROUP BY p.priority, p.sla_target_hours;
CREATE OR REPLACE VIEW vw_open_backlog AS
SELECT t.team, COUNT(*) AS open_tickets
FROM fact_tickets f JOIN dim_team t ON t.team_key=f.team_key
WHERE f.open_flag=1 GROUP BY t.team;
