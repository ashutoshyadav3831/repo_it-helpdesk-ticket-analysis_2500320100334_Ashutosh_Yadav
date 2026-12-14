# Data Quality Report

From `reports/data_quality_log.csv` (P6 cleaning, no rows silently dropped).

| Issue | Rule applied | Rows affected |
|---|---|---|
| Duplicate ticket_id | Keep first occurrence, remove duplicates | 60 |
| Inconsistent text in priority | Trim spaces; standardise case | 0 |
| Inconsistent text in category | Trim spaces; standardise case | 0 |
| Inconsistent text in subcategory | Trim spaces; standardise case | 0 |
| Inconsistent text in status | Trim spaces; standardise case | 0 |
| Inconsistent text in team | Trim spaces; standardise case | 0 |
| Inconsistent text in department | Trim spaces; standardise case | 0 |
| Inconsistent text in region | Trim spaces; standardise case | 40 |
| Inconsistent text in channel | Trim spaces; standardise case | 0 |
| Category case variants | Map to standard category spelling | 70 |
| Invalid priority 'Urgent' | Map to 'High' (nearest SRS priority) | 30 |
| Missing department | Fill with 'Unknown' | 50 |
| Missing team | Fill with 'Unknown' | 30 |
| Closed date before created date (FR4) | Flag invalid; exclude from resolution averages; keep row | 39 |
| No close time / open backlog (FR3) | Flag open; exclude from averages; count as backlog | 902 |
| Reopened tickets (FR5) | Flag reopen_count >= 1; keep final closure | 1220 |
| Weekend-created tickets (FR6) | Flag Saturday/Sunday creation | 1451 |

Raw file: 12,060 rows (12,000 tickets + 60 injected duplicates). Clean file: 12,000 rows; 99.65% of closed tickets have valid timestamps.
