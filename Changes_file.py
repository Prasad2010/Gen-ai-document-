print("\n===== BALANCE TYPE DIAGNOSTIC =====")

balance_col = "Balance Type"

print("\nOriginal dataframe:")
print(merged_df[balance_col].value_counts(dropna=False))

print("\nFiltered dataframe:")
print(filtered_df[balance_col].value_counts(dropna=False))

print("\nTransaction Party vs Balance Type:")
print(
    pd.crosstab(
        filtered_df["Transaction Party"],
        filtered_df[balance_col],
        dropna=False
    )
)

print("\nUnique balance types:")
print(filtered_df[balance_col].unique())
