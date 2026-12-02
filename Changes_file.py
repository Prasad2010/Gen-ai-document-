# Investigate missing Balance Type records

balance_col = "Balance Type"

missing_balance_df = filtered_df[
    filtered_df[balance_col].isna()
].copy()

print("\n===== MISSING BALANCE TYPE ANALYSIS =====")

print("Total missing records:", len(missing_balance_df))

print("\nFinancial amount distribution:")

print(
    missing_balance_df[
        "Amount in K EUR"
    ].describe()
)

print("\nSample missing Balance Type records:")

print(
    missing_balance_df.head(10).to_string()
)

print("\nTransaction Party distribution:")

print(
    missing_balance_df["Transaction Party"].value_counts()
)
