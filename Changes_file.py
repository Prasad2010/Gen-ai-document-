# ==========================================
# TRANSACTION PARTY FILTER
# ==========================================

selected_parties = ["Inter-Company"]

filtered_df = filter_by_transaction_party(
    df=merged_df,
    selected_party=selected_parties
)

print("\n===== TRANSACTION PARTY FILTER CHECK =====")
print("Selected parties:", selected_parties)
print("Original records:", len(merged_df))
print("Filtered records:", len(filtered_df))

print(filtered_df["Transaction Party"].value_counts(dropna=False))
