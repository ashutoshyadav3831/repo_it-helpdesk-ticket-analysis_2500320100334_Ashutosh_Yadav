# Outputs after every prompt — IT Help-Desk Ticket Analysis (Operations)

| Prompt | Output file(s) | Result |
|---|---|---|
| P1 Choose & Define | docs/00_P1_Problem_Objectives_Business_Questions.pdf (your file) | Problem, 4 objectives, 5 business questions, KPI definitions |
| P2 Synopsis | docs/01_Synopsis.pdf (your file) | Scope, tools, 6-week plan |
| P3 SRS | docs/02_SRS.pdf (your file) | FR1–FR18, NFR1–NFR8, acceptance criteria |
| P4 Dataset | src/01_generate_data.py → data/raw/tickets_raw.csv | 12,000 synthetic 2025 tickets (+60 duplicates injected), seed 42 |
| P5 Data Dictionary | docs/Data_Dictionary.xlsx | 23 columns: type, description, example |
| P6 Cleaning | src/02_clean_data.py → data/clean/tickets_clean.csv, reports/data_quality_log.csv | 12,000 clean rows, 99.65% valid timestamps |
| P7 Data Model | sql/schema.sql, docs/ER_Diagram_Description.md | Star schema + Oracle changes |
| P8 Load + SQL | src/03_load_and_query.py, sql/queries.sql, reports/sql_results/query_1–7.csv, data/helpdesk.db | 7 queries incl. JOIN, CASE, LAG |
| P9 Analysis & Charts | src/04_analysis_charts.py, reports/kpis.json, reports/charts/ (4 PNG) | Avg 28.15 hrs, breach 27.20%, backlog 902 |
| P10 Notebook | notebooks/Analysis.ipynb | Markdown + code, insights with numbers |
| P11 Streamlit | app/streamlit_app.py | 5 KPI cards, filters, 3 charts, drill-down table |
| P12 Power BI Model | powerbi/PowerBI_Guide_P12_P13.md | Click-by-click load, relationships, 8 DAX measures |
| P13 Power BI Report | powerbi/PowerBI_Guide_P12_P13.md | 3-page layout, slicers, drill-through (.pbix built in Power BI Desktop) |
| P14 Excel Route | excel/IT_HelpDesk_Workbook.xlsx, excel/Excel_Route_P14.md | Dashboard formulas, pivots, Verification_20 = 20/20 match |
| P15 Tests | tests/test_pipeline.py, reports/test_results.csv | 10/10 PASS |
| P16 README | README.md | Results, structure, 5 run steps, AI usage |
| P17 Report | docs/03_Report.docx + docs/03_Report.pdf | Full final report with charts/tables |

Still yours to do: build the .pbix in Power BI Desktop (guide given),
upload to GitHub and record the demo video (FR18).
