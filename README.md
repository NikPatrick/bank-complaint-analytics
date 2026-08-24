# Bank Complaint & Service-Ops Analytics

An end-to-end BI project analyzing 1.28 million US bank complaint records — built with Barclays' Data Solutions Analyst role in mind, and specifically investigating how Barclays' own complaint-handling performance compares to the broader market.

**Full write-up:** [CASE_STUDY.md](./CASE_STUDY.md)

## Headline finding

Barclays Bank Delaware resolves complaints on time in **99.93%** of cases, vs. **97.48%** across all other companies in the dataset. The real opportunity isn't response speed — it's reducing billing-dispute and fraud-related contact volume at the source. Full reasoning in the case study.
## Dashboard Preview **Overview page** — market-wide volume, trend, and the Barclays-vs-market comparison: ![Dashboard Overview](images/Page-1.png) **Barclays Deep-Dive page** — filtered exclusively to Barclays, top issues and top states: ![Barclays Deep-Dive](images/page-2.png)
## Pipeline

Raw CFPB data → profiled and cleaned in Python → modeled and queried in SQL → visualized in Power BI. Every number on the dashboard traces back to a SQL query that was validated before the chart was built.

1. **`scripts/explore.py`** — profiles the raw dataset: structure, missing values, duplicates, key column distributions.
2. **`scripts/clean.py`** — drops unusable columns, parses dates, consolidates an inconsistent product taxonomy (18 raw categories → 11), and flags where the `Consumer disputed?` field is reliable (CFPB phased it out after 2016).
3. **`scripts/load_to_sql.py`** — loads the cleaned data into a local SQLite database.
4. **`scripts/queries.sql`** / **`scripts/run_queries.py`** — 7 exploratory queries covering volume, timeliness, disputes, and company-level comparisons.
5. **`bank_complaint_dashboard.pbix`** — a two-page Power BI report:
   - **Page 1 (Overview):** total volume, timely-response trend, top companies, and the Barclays-vs-market comparison.
   - **Page 2 (Barclays Deep-Dive):** filtered exclusively to Barclays — top complaint issues and top states by volume.

## Data source

CFPB Consumer Complaint Database (~Dec 2011 – mid 2019), accessed as a static Kaggle snapshot. Note: the CFPB paused publication of complaint narratives and public visualizations in August 2026 — this project uses historical data and is a demonstration of analytical process, not a live operational view.

## Tech stack

Python (pandas) · SQL (SQLite) · Power BI (Power Query, DAX) · Git/GitHub

## Reproducing this locally

```
pip install pandas
python scripts/explore.py
python scripts/clean.py
python scripts/load_to_sql.py
python scripts/run_queries.py
```

Then open `bank_complaint_dashboard.pbix` in Power BI Desktop.
