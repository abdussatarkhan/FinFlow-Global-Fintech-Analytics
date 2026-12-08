"""FinFlow Global FinTech Synthetic Data Generator."""

import argparse
import os
import numpy as np
import pandas as pd


def generate_dataset(
    n_merchants: int = 200,
    n_transactions: int = 5000,
    output_dir: str = "data",
    seed: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Generate synthetic merchant dimension and FinTech transaction fact CSVs."""
    os.makedirs(output_dir, exist_ok=True)
    rng = np.random.default_rng(seed)

    merchants = [
        {
            "merchant_id": f"M_{i:04d}",
            "merchant_name": f"Merchant Enterprise {i}",
            "industry": str(rng.choice(["SaaS", "E-Commerce", "Marketplace", "Travel", "Gaming"])),
            "tier": str(rng.choice(["Enterprise", "Mid-Market", "SMB"], p=[0.15, 0.35, 0.50])),
            "country": str(rng.choice(["USA", "GBR", "DEU", "SGP", "ARE"])),
        }
        for i in range(1, n_merchants + 1)
    ]
    df_merchants = pd.DataFrame(merchants)
    df_merchants.to_csv(os.path.join(output_dir, "dim_merchant.csv"), index=False)

    df_tx = pd.DataFrame(
        {
            "transaction_id": [f"TX_{i:07d}" for i in range(1, n_transactions + 1)],
            "merchant_id": rng.choice(df_merchants["merchant_id"], n_transactions),
            "gross_amount_usd": np.round(rng.exponential(scale=350, size=n_transactions) + 10, 2),
            "is_fraud_flagged": rng.choice([0, 1], size=n_transactions, p=[0.985, 0.015]),
        }
    )
    df_tx["net_revenue_usd"] = np.round(
        df_tx["gross_amount_usd"] * rng.uniform(0.018, 0.029, n_transactions), 4
    )
    df_tx.to_csv(os.path.join(output_dir, "fact_transactions.csv"), index=False)
    print(f"Synthetic FinTech transactions generated successfully in {output_dir}/")
    return df_merchants, df_tx


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="FinFlow Synthetic Data Generator")
    parser.add_argument("--merchants", type=int, default=200)
    parser.add_argument("--records", type=int, default=5000)
    parser.add_argument("--out", type=str, default="data")
    args = parser.parse_args()
    generate_dataset(n_merchants=args.merchants, n_transactions=args.records, output_dir=args.out)
