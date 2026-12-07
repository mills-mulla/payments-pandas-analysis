import pandas as pd
from payments.load import load_transactions

def test_load_transactions_reads_and_types(tmp_path):
    csv = tmp_path / "t.csv"
    csv.write_text(
        "transaction_id,timestamp,customer_id,product,channel,amount,status,error_code\n"
        "1,2026-10-01 10:00:00,5,basic,mpesa,500,success,\n"
        "2,2026-10-01 11:00:00,6,premium,card,KES 2500,failed,E01\n"
    )
    df = load_transactions(csv)
    assert len(df) == 2
    assert df["transaction_id"].dtype == "int64"
    assert pd.api.types.is_string_dtype(df["amount"])
    assert df["error_code"].isna().iloc[0]