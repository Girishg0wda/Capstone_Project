
-- Bluestock Mutual Fund Analytics - Analytical SQL Queries
-- 1. Top 5 funds by latest NAV
SELECT f.scheme_name,
       p.latest_nav
FROM fact_performance p
JOIN dim_fund f
ON p.scheme_code = f.scheme_code
ORDER BY p.latest_nav DESC
LIMIT 5;

-- 2. Average NAV by Year-Month
SELECT d.year,
       d.month,
       ROUND(AVG(n.nav),2) AS avg_nav
FROM fact_nav n
JOIN dim_date d
ON n.date_id = d.date_id
GROUP BY d.year,d.month
ORDER BY d.year,d.month;

-- 3. Monthly Transaction Amount
SELECT d.year,
       d.month,
       ROUND(SUM(t.amount),2) AS total_amount
FROM fact_transactions t
JOIN dim_date d
ON t.date_id=d.date_id
GROUP BY d.year,d.month
ORDER BY d.year,d.month;

-- 4. Transaction Type Distribution
SELECT transaction_type,
       COUNT(*) AS transactions,
       ROUND(SUM(amount),2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type;

-- 5. Top 10 Funds by Sharpe Ratio
SELECT f.scheme_name,
       p.sharpe_ratio
FROM fact_performance p
JOIN dim_fund f
ON p.scheme_code=f.scheme_code
ORDER BY p.sharpe_ratio DESC
LIMIT 10;

-- 6. Highest CAGR Funds
SELECT f.scheme_name,
       p.cagr_pct
FROM fact_performance p
JOIN dim_fund f
ON p.scheme_code=f.scheme_code
ORDER BY p.cagr_pct DESC
LIMIT 10;

-- 7. Highest Drawdown Funds
SELECT f.scheme_name,
       p.max_drawdown_pct
FROM fact_performance p
JOIN dim_fund f
ON p.scheme_code=f.scheme_code
ORDER BY p.max_drawdown_pct ASC
LIMIT 10;

-- 8. Category-wise Fund Count
SELECT category,
       COUNT(*) AS total_funds
FROM dim_fund
GROUP BY category
ORDER BY total_funds DESC;

-- 9. Top 10 Most Purchased Funds
SELECT f.scheme_name,
       COUNT(*) AS transaction_count,
       ROUND(SUM(t.amount),2) AS invested_amount
FROM fact_transactions t
JOIN dim_fund f
ON t.scheme_code=f.scheme_code
GROUP BY f.scheme_name
ORDER BY transaction_count DESC
LIMIT 10;

-- 10. Monthly NAV Trend
SELECT d.year,
       d.month,
       f.scheme_name,
       ROUND(AVG(n.nav),2) AS avg_nav
FROM fact_nav n
JOIN dim_date d
ON n.date_id=d.date_id
JOIN dim_fund f
ON n.scheme_code=f.scheme_code
GROUP BY d.year,d.month,f.scheme_name
ORDER BY d.year,d.month,f.scheme_name;
