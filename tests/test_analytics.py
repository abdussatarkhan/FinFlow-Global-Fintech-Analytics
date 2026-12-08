"""Automated tests for FinFlow Global FinTech synthetic pipeline & metrics."""

import importlib.util
import os
import pandas as pd


def _load_generator():
    script_path = os.path.join(os.path.dirname(__file__), "..", "scripts", "01_generate_synthetic_data.py")
    spec = importlib.util.spec_from_file_location("finflow_gen", script_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_data_generation(tmp_path):
    mod = _load_generator()
    df_m, df_tx = mod.generate_dataset(n_merchants=40, n_transactions=250, output_dir=str(tmp_path))

    merchant_csv = tmp_path / "dim_merchant.csv"
    tx_csv = tmp_path / "fact_transactions.csv"
    assert merchant_csv.is_file()
    assert tx_csv.is_file()

    merchants = pd.read_csv(merchant_csv)
    tx = pd.read_csv(tx_csv)
    assert len(merchants) == 40
    assert len(tx) == 250
    assert set(tx["merchant_id"]).issubset(set(merchants["merchant_id"]))
    assert (tx["gross_amount_usd"] > 0).all()
    assert (tx["net_revenue_usd"] > 0).all()
    assert set(tx["is_fraud_flagged"]).issubset({0, 1})
    take_rate = tx["net_revenue_usd"] / tx["gross_amount_usd"]
    assert ((take_rate >= 0.017) & (take_rate <= 0.030)).all()
    assert df_tx["net_revenue_usd"].sum() > 0
