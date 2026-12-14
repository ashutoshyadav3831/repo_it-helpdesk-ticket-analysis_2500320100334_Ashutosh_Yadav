# Project outputs — IT Help-Desk Ticket Analysis (Operations)

| Phase | Output file(s) | Result |
|---|---|---|
| Problem definition | docs/00_P1_Problem_Objectives_Business_Questions.pdf | Problem, 4 objectives, 5 business questions, KPI definitions |
| Synopsis | docs/01_Synopsis.pdf | Scope, tools, 6-week plan |
| SRS | docs/02_SRS.pdf | FR1–FR18, NFR1–NFR8, acceptance criteria |
| Dataset | src/01_generate_data.py, data/raw/tickets_raw.csv | 12,000 synthetic 2025 tickets (+60 duplicates injected), seed 42 |
| Data dictionary | docs/Data_Dictionary.xlsx | 23 columns: type, description, example |
| Cleaning | src/02_clean_data.py, data/clean/tickets_clean.csv, reports/data_quality_log.csv | 12,000 clean rows, 99.65% valid timestamps |
| Data model | sql/schema.sql, diagrams/ER_diagram.png | Star schema: 1 fact + 6 dimension tables |
| Load + SQL | src/03_load_and_query.py, sql/queries.sql, reports/sql_results/ | 7 queries incl. JOIN, CASE, LAG |
| Analysis & charts | src/04_analysis_charts.py, reports/kpis.json, visualizations/ | Avg 28.15 hrs, breach 27.20%, backlog 902 |
| Notebook | notebook/Analysis.ipynb | Markdown + code, insights with numbers |
| Streamlit dashboard | app.py | KPI cards, filters, charts, drill-down table |
| Power BI dashboard | powerbi/IT_HelpDesk_Dashboard.pbix | 3 pages: Overview, Category and Team, Trends and Quality |
| Excel route | excel/IT_HelpDesk_Workbook.xlsx | Dashboard formulas, pivots, 20-ticket verification |
| Tests | tests/, reports/test_results.csv | 10/10 PASS |
| Final report | docs/03_Report.docx, docs/03_Report.pdf | Full final report with charts and tables |

Remaining: record the demo video (FR18) and add its link to the README Demo section.
