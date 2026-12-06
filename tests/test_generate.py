import pandas as pd
from payments.generate import make_transactions

COLUMNS = [
    "transaction_id",
    "timestamp",
    "customer_id",
    "product",
    "channel",
    "amount",
    "status",
    "error_code",
]

def test_make_transactions_shape_and_columns():
    df = make_transactions(n_rows=100, seed=1)
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 100  
    assert list(df.columns) == COLUMNS

def test_same_seed_gives_same_data():
    first = make_transactions(n_rows=100, seed=5)
    second = make_transactions(n_rows=100, seed=5) 
    
    pd.testing.assert_frame_equal(first, second)

def test_error_codes_only_on_failed_rows():
    df = make_transactions(n_rows=1000, seed=2)
    failed = df["status"] == "failed"
    assert (df.loc[failed, "error_code"] != "").all()
    assert (df.loc[~failed, "error_code"] == "").all()