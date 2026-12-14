-- Oracle version of the star schema (P7). SQLite version in schema.sql is the
-- one executed by src/03_load_and_query.py; run this in Oracle SQL Developer.
CREATE TABLE dim_date (
  date_key NUMBER(10) PRIMARY KEY, full_date DATE NOT NULL,
  month VARCHAR2(7) NOT NULL, weekday VARCHAR2(10) NOT NULL,
  weekend_flag NUMBER(1) NOT NULL CHECK (weekend_flag IN (0,1)));
CREATE TABLE dim_category (
  category_key NUMBER(10) PRIMARY KEY, category VARCHAR2(50) NOT NULL UNIQUE,
  subcategory VARCHAR2(50));
CREATE TABLE dim_team (team_key NUMBER(10) PRIMARY KEY, team VARCHAR2(50) NOT NULL UNIQUE);
CREATE TABLE dim_priority (
  priority_key NUMBER(10) PRIMARY KEY, priority VARCHAR2(20) NOT NULL UNIQUE,
  sla_target_hours NUMBER(10) NOT NULL CHECK (sla_target_hours > 0));
CREATE TABLE dim_department (
  department_key NUMBER(10) PRIMARY KEY, department VARCHAR2(50) NOT NULL UNIQUE);
CREATE TABLE dim_region (region_key NUMBER(10) PRIMARY KEY, region VARCHAR2(50) NOT NULL UNIQUE);
CREATE TABLE fact_tickets (
  ticket_id VARCHAR2(20) PRIMARY KEY,
  date_key NUMBER(10) NOT NULL REFERENCES dim_date(date_key),
  category_key NUMBER(10) NOT NULL REFERENCES dim_category(category_key),
  team_key NUMBER(10) NOT NULL REFERENCES dim_team(team_key),
  priority_key NUMBER(10) NOT NULL REFERENCES dim_priority(priority_key),
  department_key NUMBER(10) NOT NULL REFERENCES dim_department(department_key),
  region_key NUMBER(10) NOT NULL REFERENCES dim_region(region_key),
  status VARCHAR2(20) NOT NULL CHECK (status IN ('Open','Resolved','Closed')),
  channel VARCHAR2(30), agent_id VARCHAR2(20),
  resolution_hours NUMBER(10,2) CHECK (resolution_hours IS NULL OR resolution_hours >= 0),
  sla_breached NUMBER(1) CHECK (sla_breached IN (0,1)),
  reopen_count NUMBER(10) NOT NULL CHECK (reopen_count >= 0),
  reopened_flag NUMBER(1) NOT NULL CHECK (reopened_flag IN (0,1)),
  open_flag NUMBER(1) NOT NULL CHECK (open_flag IN (0,1)),
  satisfaction_score NUMBER(3,2) CHECK (satisfaction_score BETWEEN 1 AND 5));
-- Load data/clean/*.csv with SQL Developer import or SQL*Loader, dimensions first.
