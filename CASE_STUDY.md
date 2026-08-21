# Bank Complaint & Service-Ops Analytics: A Barclays Case Study

## Business Question

How does Barclays' complaint-handling performance actually compare to the broader market, and where should operational attention be focused? This project was built to answer that question the way a Data Solutions Analyst would be expected to — starting from raw regulatory data, not a pre-cleaned sample.

## Data

- **Source:** U.S. Consumer Financial Protection Bureau (CFPB) Consumer Complaint Database, accessed as a static Kaggle snapshot rather than a live pull.
- **Scope:** 1,282,355 complaints spanning December 2011 through mid-2019, across 18 raw product categories and thousands of companies.
- **A note on currency:** the CFPB paused publication of complaint narratives and public visualizations in August 2026. This project uses historical data and should be read as a demonstration of analytical process, not a real-time view of complaint volume.

## Approach

The pipeline follows four stages, each validated before moving to the next:

1. **Profiling** (Python/pandas) — structure, completeness, uniqueness, and consistency checks on the raw file before any cleaning decision was made.
2. **Cleaning** (Python/pandas) — column pruning, type correction, and category consolidation, guided entirely by what profiling surfaced.
3. **Modeling** (SQL/SQLite) — a queryable schema with 7 exploratory queries covering volume, timeliness, disputes, and company-level comparisons.
4. **Reporting** (Power BI/DAX) — a two-page dashboard: a market-wide overview, and a Barclays-specific deep dive.

Every number in the dashboard traces back to a SQL query that was checked before the visual was built — not the other way around.

## Data Quality Findings

Two issues surfaced during profiling that would have quietly produced misleading charts if missed:

**Product taxonomy inconsistency.** CFPB renamed several product categories partway through this data's history — for example, "Credit reporting" became "Credit reporting, credit repair services, or other personal consumer reports," and "Bank account or service" became "Checking or savings account." Left as-is, these would appear as separate, artificially split categories on any product-volume chart. All 18 raw categories were mapped down to 11 consolidated categories, validated by confirming the mapped totals summed to the original row count exactly (1,282,355 — no rows lost or duplicated).

**"Consumer disputed?" field discontinuation.** This field was 0% missing for every year from 2011–2016, jumped to 70.2% missing in 2017, and was 100% missing by 2018. This isn't random missingness — CFPB stopped collecting it. Rather than dropping the field or computing a misleading "disputed rate" across the full time range (which would show disputes appearing to vanish after 2017, when really the question just stopped being asked), any analysis using this field is explicitly scoped to 2011–2016, with the limitation stated rather than hidden.

## Key Findings

**Barclays outperforms the market on response speed.** Barclays Bank Delaware resolved complaints on time in 99.93% of cases (6,854 total complaints), compared to 97.48% across all other companies in the dataset — a real, consistent gap, not a rounding artifact.

**The opportunity is in issue mix, not speed.** Barclays' top complaint categories are billing disputes, problems with a purchase shown on a statement, and identity theft/fraud — consistent with its position as a card-focused issuer. Since response speed is already strong, the more useful lever isn't faster handling; it's reducing the *volume* of these specific issue types at the source — clearer statement itemization, proactive fraud alerts, and billing-dispute self-service tools would target the actual complaint mix rather than a speed metric that's already near-ceiling.

**Geographic concentration is unsurprising but confirmable.** California, New York, Florida, and Texas lead complaint volume — consistent with population distribution, not evidence of a regional service problem.

## Recommendation

Barclays should not treat this as a speed problem. The data suggests investment is better spent on **reducing billing-dispute and fraud-related contact volume upstream** — through clearer transaction descriptions, proactive fraud communication, and self-service dispute tools — rather than further optimizing an already-strong response-time SLA.

## Limitations

- Historical data (through ~2019); not a live operational view.
- Company-name normalization was scoped to Barclays specifically (confirmed as a single consistent spelling: "BARCLAYS BANK DELAWARE") rather than all 5,275 companies in the dataset — a deliberate scoping decision, not an oversight.
- "Consumer disputed?" analysis is only valid for 2011–2016, per the data quality finding above.
- "Consumer Loan" was kept as its own category rather than merged into "Vehicle loan or lease," because the historical category was broader than the modern split allows reconstructing — a conservative choice to avoid misrepresenting the data.

## Tools

SQL (SQLite), Python (pandas), Power BI (Power Query, DAX), Git/GitHub.
