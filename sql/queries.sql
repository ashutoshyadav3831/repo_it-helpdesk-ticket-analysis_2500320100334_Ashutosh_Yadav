-- P8: 7 SQL queries answering the 5 business questions (SQLite, Oracle notes in guide)
-- Q1 Performance: avg resolution by priority
SELECT p.priority, COUNT(*) AS closed_tickets,
       ROUND(AVG(f.resolution_hours),2) AS avg_resolution_hours
FROM fact_tickets f JOIN dim_priority p ON p.priority_key=f.priority_key
WHERE f.resolution_hours IS NOT NULL GROUP BY p.priority ORDER BY avg_resolution_hours DESC;
-- Q2 SLA compliance: breach % by category (worst first)
SELECT c.category, COUNT(*) AS closed_tickets, SUM(f.sla_breached) AS breaches,
       ROUND(100.0*SUM(f.sla_breached)/COUNT(*),2) AS breach_pct
FROM fact_tickets f JOIN dim_category c ON c.category_key=f.category_key
WHERE f.sla_breached IS NOT NULL GROUP BY c.category ORDER BY breach_pct DESC;
-- Q3 Workload trend: monthly volume with LAG month-on-month change (window function)
SELECT d.month, COUNT(*) AS tickets,
       COUNT(*) - LAG(COUNT(*)) OVER (ORDER BY d.month) AS change_vs_prev_month
FROM fact_tickets f JOIN dim_date d ON d.date_key=f.date_key
GROUP BY d.month ORDER BY d.month;
-- Q4 Weekend vs weekday (CASE expression)
SELECT CASE WHEN d.weekend_flag=1 THEN 'Weekend' ELSE 'Weekday' END AS created_on,
       COUNT(*) AS tickets, ROUND(AVG(f.resolution_hours),2) AS avg_resolution_hours,
       ROUND(100.0*AVG(f.sla_breached),2) AS breach_pct
FROM fact_tickets f JOIN dim_date d ON d.date_key=f.date_key
GROUP BY d.weekend_flag;
-- Q5 Quality: reopened vs not reopened
SELECT CASE WHEN f.reopened_flag=1 THEN 'Reopened' ELSE 'Not reopened' END AS grp,
       COUNT(*) AS tickets, ROUND(AVG(f.resolution_hours),2) AS avg_resolution_hours
FROM fact_tickets f GROUP BY f.reopened_flag;
-- Q6 Backlog and risk: open tickets by team
SELECT t.team, COUNT(*) AS open_backlog
FROM fact_tickets f JOIN dim_team t ON t.team_key=f.team_key
WHERE f.open_flag=1 GROUP BY t.team ORDER BY open_backlog DESC;
-- Q7 Overall KPIs (must match Python kpis.json - NFR3)
SELECT COUNT(*) AS total_tickets, SUM(f.open_flag) AS open_backlog,
       ROUND(AVG(f.resolution_hours),2) AS avg_resolution_hours,
       ROUND(100.0*SUM(f.sla_breached)/SUM(CASE WHEN f.sla_breached IS NOT NULL THEN 1 ELSE 0 END),2) AS sla_breach_pct,
       ROUND(100.0*AVG(f.reopened_flag),2) AS reopen_rate_pct
FROM fact_tickets f;
