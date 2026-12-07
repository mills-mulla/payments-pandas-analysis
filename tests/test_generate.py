import pandas as pd
from payments.generate import make_transactions, plant_duplicates, plant_missing_channel, plant_text_amounts, plant_mixed_timestamps, build_dataset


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

def test_plant_duplicate_repeats_ids():
    df = make_transactions(n_rows=1000, seed=3)
    dirty = plant_duplicates(df, frac=0.02, seed=3)
    assert len(dirty) == 1020
    assert dirty["transaction_id"].duplicated().sum() == 20

def test_plant_missing_channel_blanks_some_rows():
    df = make_transactions(n_rows=1000, seed=4)
    dirty = plant_missing_channel(df, frac=0.03, seed=4)
    assert dirty["channel"].isna().sum() == 30
    assert df["channel"].isna().sum() == 0

def test_plant_text_amounts_turns_some_int_strings():
    df = make_transactions(n_rows=1000, seed=5)
    dirty = plant_text_amounts(df, frac=0.02, seed=5)
    is_text = dirty["amount"].map(lambda v: isinstance(v, str))
    assert is_text.sum() == 20
    assert not df["amount"].map(lambda v: isinstance(v, str)).any()

def test_plant_mixed_timestamps_uses_two_formats():
    df = make_transactions(n_rows=1000, seed=6)
    dirty = plant_mixed_timestamps(df, frac=0.25, seed=6)
    lengths = dirty["timestamp"].str.len()
    assert (lengths == 16).sum() == 250
    assert (lengths == 19).sum() == 750

def test_airtel_fails_more_at_night():
    df = make_transactions(n_rows=20000, seed=7)
    night = df["timestamp"].dt.hour < 6
    airtel = df["channel"] == "airtel"
    failed = df["status"] == "failed"
    night_rate = failed[airtel & night].mean()
    other_rate = failed[~(airtel & night)].mean()
    assert night_rate > other_rate + 0.1

def test_built_dataset_has_planted_problems():
    df = build_dataset(n_rows=1000, seed=8)
    assert len(df) == 1010
    assert df["transaction_id"].duplicated().sum() == 10
    assert df["channel"].isna().sum() > 0