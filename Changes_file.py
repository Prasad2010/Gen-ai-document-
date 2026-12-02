print("\n===== FULL DATASET DISTRIBUTION =====")

print(
    pd.crosstab(
        merged_df["Transaction Party"],
        merged_df[balance_col],
        dropna=False
    )
)

print("\n===== FILTERED DATASET DISTRIBUTION =====")

print(
    pd.crosstab(
        filtered_df["Transaction Party"],
        filtered_df[balance_col],
        dropna=False
    )
)

print("\n===== FILTERED NON-NULL BALANCE RECORDS =====")

print(
    filtered_df.loc[
        filtered_df[balance_col].notna(),
        [ "Transaction Party", balance_col]
    ].value_counts()
)
