-- FinFlow Analytical KPI & Fraud Corridor Queries

-- 1. Net Take-Rate & Fraud Basis Points by Industry and Merchant Tier
SELECT
    m.industry,
    m.tier,
    COUNT(t.transaction_id) AS tx_count,
    ROUND(SUM(t.gross_amount_usd), 2) AS gross_tpv_usd,
    ROUND(SUM(t.net_revenue_usd), 2) AS net_revenue_usd,
    ROUND((SUM(t.net_revenue_usd) / NULLIF(SUM(t.gross_amount_usd), 0)) * 10000, 2) AS net_take_rate_bps,
    ROUND(AVG(CASE WHEN t.is_fraud_flagged THEN 1.0 ELSE 0.0 END) * 10000, 2) AS fraud_rate_bps
FROM fact_transactions t
JOIN dim_merchant m ON t.merchant_id = m.merchant_id
GROUP BY m.industry, m.tier
ORDER BY gross_tpv_usd DESC;

-- 2. Rolling 7-Day TPV and Corridor Margin Share
WITH daily_corridor AS (
    SELECT
        d.full_date,
        c.corridor_id,
        SUM(t.gross_amount_usd) AS daily_tpv_usd,
        SUM(t.fx_margin_usd) AS daily_fx_margin_usd
    FROM fact_transactions t
    JOIN dim_date d ON t.date_id = d.date_id
    JOIN dim_currency_corridor c ON t.corridor_id = c.corridor_id
    GROUP BY d.full_date, c.corridor_id
)
SELECT
    full_date,
    corridor_id,
    ROUND(daily_tpv_usd, 2) AS daily_tpv_usd,
    ROUND(AVG(daily_tpv_usd) OVER (
        PARTITION BY corridor_id
        ORDER BY full_date
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ), 2) AS rolling_7d_tpv_usd,
    ROUND(daily_fx_margin_usd, 2) AS daily_fx_margin_usd
FROM daily_corridor
ORDER BY full_date, corridor_id;
