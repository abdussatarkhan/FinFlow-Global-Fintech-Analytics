# FinFlow Data Dictionary

## Dimension Tables

- `dim_date`: Calendar date dimension (`date_id`, `full_date`, `year`, `quarter`, `month`, `month_name`, `is_weekend`, `is_quarter_end`).
- `dim_merchant`: Merchant profile (`merchant_id`, `merchant_name`, `industry`, `tier`, `country`, `onboarding_date`).
- `dim_currency_corridor`: FX corridor reference (`corridor_id`, `source_currency`, `target_currency`, `base_fx_spread_bps`).

## Fact Table

- `fact_transactions`: Payment ledger (`transaction_id`, `date_id`, `merchant_id`, `corridor_id`, `gross_amount_usd`, `interchange_fee_usd`, `fx_margin_usd`, `net_revenue_usd`, `is_fraud_flagged`).
