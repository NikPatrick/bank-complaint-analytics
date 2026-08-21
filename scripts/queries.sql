-- ============================================================
-- Exploratory queries against the complaints table
-- Run with: sqlite3 data/processed/complaints.db < scripts/queries.sql
-- (or paste individual queries into any SQLite browser)
-- ============================================================

-- 1. Overall timely response rate
SELECT
  timely_response,
  COUNT(*) AS complaint_count,
  ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM complaints), 2) AS pct_of_total
FROM complaints
GROUP BY timely_response;

-- 2. Top 15 companies by complaint volume
SELECT
  company,
  COUNT(*) AS complaint_count
FROM complaints
GROUP BY company
ORDER BY complaint_count DESC
LIMIT 15;

-- 3. Monthly complaint trend
SELECT
  strftime('%Y-%m', date_received) AS month,
  COUNT(*) AS complaint_count
FROM complaints
GROUP BY month
ORDER BY month;

-- 4. Complaint volume by clean product category
SELECT
  product_clean,
  COUNT(*) AS complaint_count
FROM complaints
GROUP BY product_clean
ORDER BY complaint_count DESC;

-- 5. Disputed rate by product
--    IMPORTANT: only counts years where CFPB was still collecting this
--    field (2011-2016) - see disputed_field_reliable flag
SELECT
  product_clean,
  COUNT(*) AS complaint_count,
  SUM(CASE WHEN consumer_disputed = 'Yes' THEN 1 ELSE 0 END) AS disputed_count,
  ROUND(100.0 * SUM(CASE WHEN consumer_disputed = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS disputed_rate_pct
FROM complaints
WHERE disputed_field_reliable = 1
GROUP BY product_clean
ORDER BY disputed_rate_pct DESC;

-- 6. Barclays vs every other company - timely response rate
SELECT
  CASE WHEN company = 'BARCLAYS BANK DELAWARE' THEN 'Barclays' ELSE 'All other companies' END AS company_group,
  COUNT(*) AS complaint_count,
  ROUND(100.0 * SUM(CASE WHEN timely_response = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS timely_response_rate_pct
FROM complaints
GROUP BY company_group;

-- 7. Barclays' top complaint issues
SELECT
  issue,
  COUNT(*) AS complaint_count
FROM complaints
WHERE company = 'BARCLAYS BANK DELAWARE'
GROUP BY issue
ORDER BY complaint_count DESC
LIMIT 10;
