print("\n===== PERIOD / BALANCE RECONCILIATION =====")

reconciliation_source = filtered_df.copy()
reconciliation_attribution = attribution_data.copy()

print("Filtered source records:", len(reconciliation_source))
print("Attribution records:", len(reconciliation_attribution))

print(
    "Filtered source total:",
    pd.to_numeric(
        reconciliation_source[amount_col], errors="coerce"
    ).sum()
)

print(
    "Attribution total:",
    pd.to_numeric(
        reconciliation_attribution[amount_col], errors="coerce"
    ).sum()
)
