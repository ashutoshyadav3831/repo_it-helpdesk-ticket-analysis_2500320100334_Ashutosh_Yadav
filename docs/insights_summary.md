# Insights Summary — IT Help-Desk Ticket Analysis

All numbers from `reports/kpis.json` (executed pipeline, 12,000 synthetic 2025 tickets).

- **Average resolution 28.15 hrs** (median 17.15 hrs); **SLA breach 27.2%**
  (3,008 of 11,059 closed tickets); **open backlog 902**; reopen rate 10.17%;
  average satisfaction 4.27/5.
- **Network is the problem area:** 958 breaches, 47.54% breach rate, 38.86 hrs
  average — worst category and worst team (Network Team, 47.59%).
- **Security** is second-worst by rate (40.03%) despite fewer tickets (742).
- **Weekend-created tickets breach far more:** 40.97% vs 25.29% on weekdays —
  weekend cover is the clearest operational fix.
- By priority, High breaches most (28.57%, target 8h); Critical averages
  3.22 hrs against a 4h target but still breaches 25.22%.

## Recommendations
1. Add weekend triage cover, or pause the SLA clock outside working hours and
   re-measure — the current calendar-hour rule drives the weekend gap.
2. Review Network capacity/root causes first; it alone is 958 of 3,008 breaches.
3. Investigate reopened tickets (10.17%) — first-fix quality, not just speed.
