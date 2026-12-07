import numpy as np 
import pandas as pd 

PRODUCTS = ["basic", "standard", "premium"]
PRICES = {"basic": 500, "standard": 1000, "premium": 2500}
ERROR_CODES = ["E01", "E02", "E03"]
CHANNELS = ["mpesa", "card", "airtel"]

def make_transactions(n_rows, seed=None):
    rng = np.random.default_rng(seed)
    product = rng.choice(PRODUCTS, n_rows)
    channel = rng.choice(CHANNELS, n_rows)
    seconds = rng.integers(0, 30 * 24 * 3600, n_rows)
    timestamp = pd.Timestamp("2026-10-01") + pd.to_timedelta(seconds, unit="s")
    night = timestamp.hour < 6
    fail_prob = np.where((channel == "airtel") & night, 0.35, 0.10)
    status = np.where(rng.random(n_rows) < fail_prob, "failed", "success")
    error_code = np.where(status == "failed", rng.choice(ERROR_CODES, n_rows), "")

    return pd.DataFrame(
        {
            "transaction_id": np.arange(1, n_rows + 1),
            "timestamp": timestamp,
            "customer_id": rng.integers(1, 2001, n_rows),
            "product": product,
            "channel": channel,
            "amount": pd.Series(product).map(PRICES),
            "status": status,
            "error_code": error_code,
        }
    )

def plant_duplicates(df, frac=0.01, seed=None):
    n_dupes = int(len(df) * frac)
    copies = df.sample(n=n_dupes, random_state=seed)
    return pd.concat([df, copies], ignore_index=True)

def plant_missing_channel(df, frac=0.03, seed=None):
    rng = np.random.default_rng(seed)
    n_missing = int(len(df) * frac)
    rows = rng.choice(len(df), size=n_missing,replace=False)
    out = df.copy()
    out.loc[out.index[rows], "channel"] = np.nan
    return out

def plant_text_amounts(df, frac=0.02, seed=None):
    rng = np.random.default_rng(seed)
    n_text = int(len(df) * frac)
    rows = rng.choice(len(df), size=n_text, replace=False)
    out = df.copy()
    out["amount"] = out["amount"].astype(object)
    col = out.columns.get_loc("amount")
    out.iloc[rows, col] = out["amount"].iloc[rows].map(lambda a: f"KES {a: ,}")
    return out


def plant_mixed_timestamps(df, frac=0.25, seed=None):
    rng = np.random.default_rng(seed)
    n_alt = int(len(df) * frac)
    rows = rng.choice(len(df), size=n_alt, replace=False)
    out = df.copy()
    out["timestamp"] = out["timestamp"].dt.strftime("%Y-%m-%d %H:%M:%S")
    col = out.columns.get_loc("timestamp")
    out.iloc[rows, col] = df["timestamp"].iloc[rows].dt.strftime("%d/%m/%Y %H:%M").to_numpy()
    return out

def build_dataset(n_rows=50000, seed=42):
    df = make_transactions(n_rows, seed)
    df = plant_missing_channel(df, 0.03, seed)
    df = plant_text_amounts(df, 0.02, seed)
    df = plant_mixed_timestamps(df, 0.25, seed)
    df = plant_duplicates(df, 0.01, seed)
    return df

if __name__ == "__main__":
    build_dataset().to_csv("data/transactions.csv", index=False)