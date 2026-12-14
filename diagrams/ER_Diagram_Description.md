# P7 — Star Schema & ER Diagram (draw this in draw.io)

Centre table **fact_tickets** (one row per ticket, PK `ticket_id`) with
measures `resolution_hours`, `sla_breached`, `reopen_count`, `reopened_flag`,
`open_flag`, `satisfaction_score`, and degenerate fields `status`, `channel`, `agent_id`.

Dimension tables around it, each joined many-to-one from the fact:
- **dim_date** (`date_key` PK = YYYYMMDD, full_date, month, weekday, weekend_flag)
- **dim_category** (`category_key` PK, category, subcategory)
- **dim_team** (`team_key` PK, team)
- **dim_priority** (`priority_key` PK, priority, sla_target_hours)
- **dim_department** (`department_key` PK, department)
- **dim_region** (`region_key` PK, region)

Draw: fact_tickets in the middle, six dimension boxes around it, a line from
each `*_key` foreign key in the fact to the matching dimension primary key,
labelled "many tickets : one dimension row". CREATE TABLE statements with
PK/FK/CHECK constraints are in `sql/schema.sql`.

## What must change for Oracle
- `TEXT` → `VARCHAR2(50)`, `INTEGER` → `NUMBER(10)`, `REAL` → `NUMBER(10,2)`.
- Remove `PRAGMA foreign_keys = ON;` (Oracle enforces FKs by default).
- Dates stored as `DATE`/`TIMESTAMP`, loaded with `TO_DATE(...)` / `TO_TIMESTAMP(...)`.
- `DROP TABLE IF EXISTS` → check `USER_TABLES` or drop without IF EXISTS.
- JOIN, GROUP BY, CASE and LAG window function work the same in Oracle.
