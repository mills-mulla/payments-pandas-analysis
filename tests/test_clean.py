import pandas as pd

# loans = pd.DataFrame({"loan_id": [1, 2, 2, 4, 5], "book": ["a", "b", "c", "d", "e"]})
# clean = loans.drop_duplicates(subset="loan_id", keep="first").reset_index(drop=True)

# print(len(loans), len(clean))
# print(clean)

# def test_remove_duplicate_transactions():
df = pd.read_csv("data/transactions.csv")
clean_df = df.drop_duplicates(subset="transaction_id", keep="first").reset_index(drop=True)

    
print(len(df), len(clean_df))
print(clean_df)
    
    # assert len(clean_df) == 4
    # assert clean_df["transaction_id"].tolist() == [1, 2, 4, 5]
