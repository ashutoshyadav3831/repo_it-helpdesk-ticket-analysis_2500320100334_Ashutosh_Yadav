# IT Help-Desk Ticket Analysis: Problem, Objectives & Business Questions

## Problem Statement

The IT help-desk handles thousands of support tickets a year, but management has no consolidated view of how long tickets take to resolve or how often they miss their Service Level Agreement (SLA) targets. Data issues such as reopened tickets, tickets with no close time, and weekend-created tickets distort manual reports and hide where delays actually occur. This project cleans and models the ticket data using Python and Oracle SQL, and delivers a Power BI dashboard showing average resolution time, SLA breach percentage, and ticket volume by priority and category, so the IT team can find the causes of breaches and act on them.

## Measurable Objectives

1. **Data quality:** Clean the ticket dataset in Python so that at least 99% of retained tickets have valid, logically ordered timestamps (close time after create time). Document every reopened, missing-close-time and weekend case in a data-quality report.
2. **KPI accuracy:** Calculate average resolution time and SLA breach percentage in both Python and Oracle SQL. The results must match, and manual verification of 20 sampled tickets must show 100% agreement.
3. **Reporting:** Build a Power BI dashboard with at least 5 KPI cards (total tickets, average resolution time, SLA breach %, reopen rate, open backlog), slicers for priority, category, team and month, and drill-down from category to individual ticket.
4. **Insight:** Identify the top 3 categories or teams responsible for the most SLA breaches, and propose at least 3 data-backed recommendations, for example a target to cut breach percentage by 10 percentage points for the worst-performing priority level.

## Five Business Questions

1. **Performance:** What is the overall average resolution time, and how does it differ by priority and category?
2. **SLA compliance:** What percentage of tickets breached SLA, and which priority levels and categories have the highest breach rates?
3. **Workload and trend:** How does ticket volume vary by month, day of week and weekend versus weekday, and does this explain spikes in breaches?
4. **Quality:** What share of tickets are reopened, which categories reopen most often, and how much longer do they take to resolve?
5. **Backlog and risk:** How many tickets have no close time or are still open past their SLA deadline, and which teams hold them?

## KPI Definitions

| KPI | Definition |
|---|---|
| Resolution time | Closed time minus created time, in hours |
| SLA breach % | Tickets with resolution time above the priority's SLA target / total closed tickets x 100 |
| Reopen rate | Tickets reopened at least once / total tickets x 100 |
| Open backlog | Tickets with no close time |
