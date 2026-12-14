-- Oracle versions of the 7 business queries (see queries.sql for executed SQLite)
-- Q1 tickets + breach % by category
SELECT c.category, COUNT(*) tickets, ROUND(100*AVG(f.sla_breached),2) breach_pct
FROM fact_tickets f JOIN dim_category c ON c.category_key=f.category_key
WHERE f.resolution_hours IS NOT NULL GROUP BY c.category ORDER BY breach_pct DESC;
-- Q2 monthly trend with LAG (month-over-month change)
SELECT d.month, COUNT(*) tickets,
       COUNT(*) - LAG(COUNT(*)) OVER (ORDER BY d.month) AS change_vs_prev_month
FROM fact_tickets f JOIN dim_date d ON d.date_key=f.date_key
GROUP BY d.month ORDER BY d.month;
-- Q3 CASE: breach band by priority
SELECT p.priority,
       CASE WHEN AVG(f.sla_breached) >= 0.30 THEN 'High breach'
            WHEN AVG(f.sla_breached) >= 0.20 THEN 'Medium breach'
            ELSE 'Low breach' END AS breach_band
FROM fact_tickets f JOIN dim_priority p ON p.priority_key=f.priority_key
WHERE f.resolution_hours IS NOT NULL GROUP BY p.priority;
-- Remaining queries (team, region, weekend vs weekday, backlog) follow the
-- same JOIN/GROUP BY pattern as queries.sql; Oracle differences: FETCH FIRST
-- n ROWS ONLY instead of LIMIT, TO_CHAR(date,'YYYY-MM') for month text.
