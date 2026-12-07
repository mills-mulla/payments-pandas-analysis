import pandas as pd 

def test_remove_duplicate_transactions():
    df = pd.read_csv("data/transactions.csv")
    clean_df = df.drop_duplicates(subset="transaction_id", keep="first").reset_index(drop=True)
    # print(len(df), len(clean_df))
    # print(clean_df)
    return clean_df
        
