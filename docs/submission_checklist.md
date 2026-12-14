# Demo Video Script + Final Submission Checklist (FR18)

Do the last 3 steps in this order: **1) Power BI file → 2) GitHub upload →
3) Demo video.** Record the video last, so it can show the Power BI dashboard
and the GitHub page.

---

## Step 1 — Power BI (about 20 minutes, on your laptop)
Follow `powerbi/PowerBI_Guide_P12_P13.md` exactly.
Save the file as `powerbi/IT_HelpDesk_Dashboard.pbix`.
Check the 5 cards show: Total **12,000** · Avg Resolution **28.15 hrs** ·
SLA Breach **27.20%** · Reopen **10.17%** · Open Backlog **902**.

## Step 2 — GitHub upload
1. github.com → New repository → name: `IT-HelpDesk-Ticket-Analysis`
2. Do NOT tick "Add a README" (your README.md is already in the folder).
3. Upload the **whole project folder** (all folders inside it), so
   `README.md` sits at the top level of the repository.
4. Copy the repository link.

## Step 3 — Demo video (3–4 minutes, screen recording)
Keep these open before you start: project folder, `docs/03_Report.pdf`,
Excel workbook, Power BI dashboard, GitHub page.

| Time | Show on screen | Say this |
|---|---|---|
| 0:00 | Report first page | "Hello, I am Ashutosh Yadav, roll number 2500320100334. My project is IT Help-Desk Ticket Analysis — Operations." |
| 0:20 | Project folder | "The problem: the help-desk had thousands of tickets but no clear view of resolution time and SLA breaches. I analysed 12,000 tickets from 2025." |
| 0:45 | `src/` folder, then `data/clean/` | "First I generated and cleaned the data in Python. 60 duplicates were removed and 99.65% of timestamps were valid." |
| 1:10 | `sql/schema.sql` and one query result | "Then I built a star schema in SQL — one fact table and six dimension tables — and ran 7 SQL queries." |
| 1:35 | `reports/charts/` (SLA breach by category) | "Main results: average resolution is 28.15 hours, SLA breach is 27.20%, reopen rate is 10.17%, and open backlog is 902 tickets." |
| 2:00 | Same chart | "Network is the worst category — 47.54% breach. Weekend tickets breach more, 40.97%, compared to 25.29% on weekdays." |
| 2:25 | Excel workbook dashboard | "I also built the same dashboard in Excel with live formulas. Python, SQL and Excel numbers match exactly, and all 10 tests pass." |
| 2:50 | Power BI dashboard, click one slicer | "This is the Power BI dashboard with KPI cards and slicers for priority, category, team and month." |
| 3:15 | GitHub repository page | "The full code and report are uploaded on GitHub. Thank you." |

After recording: upload the video (YouTube unlisted or Drive), then paste
the GitHub link and video link in `README.md` under **## Demo**
(replace the italic line), and re-upload README.md to GitHub.

---

## Quick viva answers
- **Why synthetic data?** "The synopsis allowed it if no real dataset was
  available. It is generated with a fixed seed, so results are repeatable."
- **What is SLA breach?** "Resolution time more than the target — Critical
  4 hours, High 8, Medium 24, Low 72."
- **Why star schema?** "One fact table for tickets, dimension tables for
  date, category, team, priority, department and region — fast filtering
  in Power BI."
- **Your main finding?** "Network breaches most at 47.54%, and weekend
  tickets breach much more than weekday tickets, so weekend staffing
  needs attention."
- **How did you verify?** "Python, SQL and Excel KPIs match, 20 tickets
  were checked manually in Excel, and 10 out of 10 tests pass."

## Final submission checklist
- [ ] `powerbi/IT_HelpDesk_Dashboard.pbix` saved inside the project folder
- [ ] Whole folder uploaded to GitHub, README visible on the repo home page
- [ ] Demo video recorded and link added to README.md (with GitHub link)
- [ ] Submit: `docs/03_Report.pdf` + zip of the whole project folder
