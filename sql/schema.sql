-- P7: Star schema for IT Help-Desk Ticket Analysis (SQLite dialect)
-- Oracle changes are noted at the bottom of docs/ER_Diagram_Description.md
PRAGMA foreign_keys = ON;
DROP TABLE IF EXISTS fact_tickets;
DROP TABLE IF EXISTS dim_date; DROP TABLE IF EXISTS dim_category;
DROP TABLE IF EXISTS dim_team; DROP TABLE IF EXISTS dim_priority;
DROP TABLE IF EXISTS dim_department; DROP TABLE IF EXISTS dim_region;

CREATE TABLE dim_date (
  date_key INTEGER PRIMARY KEY,          -- YYYYMMDD
  full_date TEXT NOT NULL, month TEXT NOT NULL,
  weekday TEXT NOT NULL, weekend_flag INTEGER NOT NULL CHECK (weekend_flag IN (0,1)));
CREATE TABLE dim_category (
  category_key INTEGER PRIMARY KEY, category TEXT NOT NULL UNIQUE, subcategory TEXT);
CREATE TABLE dim_team (team_key INTEGER PRIMARY KEY, team TEXT NOT NULL UNIQUE);
CREATE TABLE dim_priority (
  priority_key INTEGER PRIMARY KEY, priority TEXT NOT NULL UNIQUE,
  sla_target_hours INTEGER NOT NULL CHECK (sla_target_hours > 0));
CREATE TABLE dim_department (department_key INTEGER PRIMARY KEY, department TEXT NOT NULL UNIQUE);
CREATE TABLE dim_region (region_key INTEGER PRIMARY KEY, region TEXT NOT NULL UNIQUE);

CREATE TABLE fact_tickets (
  ticket_id TEXT PRIMARY KEY,
  date_key INTEGER NOT NULL REFERENCES dim_date(date_key),
  category_key INTEGER NOT NULL REFERENCES dim_category(category_key),
  team_key INTEGER NOT NULL REFERENCES dim_team(team_key),
  priority_key INTEGER NOT NULL REFERENCES dim_priority(priority_key),
  department_key INTEGER NOT NULL REFERENCES dim_department(department_key),
  region_key INTEGER NOT NULL REFERENCES dim_region(region_key),
  status TEXT NOT NULL CHECK (status IN ('Open','Resolved','Closed')),
  channel TEXT, agent_id TEXT,
  resolution_hours REAL CHECK (resolution_hours IS NULL OR resolution_hours >= 0),
  sla_breached INTEGER CHECK (sla_breached IN (0,1)),
  reopen_count INTEGER NOT NULL DEFAULT 0 CHECK (reopen_count >= 0),
  reopened_flag INTEGER NOT NULL CHECK (reopened_flag IN (0,1)),
  open_flag INTEGER NOT NULL CHECK (open_flag IN (0,1)),
  satisfaction_score REAL CHECK (satisfaction_score BETWEEN 1 AND 5));
