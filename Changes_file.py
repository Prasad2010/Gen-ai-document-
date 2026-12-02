# ==========================================
# TRANSACTION PARTY FILTER
# ==========================================

selected_parties = ["Third party", "Inter-Company"]  # Testing selection

filtered_df = filter_by_transaction_party(
    df=merged_df,
    selected_party=selected_parties
)

print("\nSELECTED TRANSACTION PARTY")
print(selected_parties)
print("Original records:", len(merged_df))
print("Filtered records:", len(filtered_df))






unknown_mask = filtered_df[grain_cols].isna().any(axis=1)

unknown_source = filtered_df.loc[unknown_mask].copy()

attribution_data = filtered_df.copy()






source_total = pd.to_numeric(
    filtered_df[amount_col], errors="coerce"
).sum()





print("Total filtered source records:", len(filtered_df))






assert len(attribution_data) == len(filtered_df)






