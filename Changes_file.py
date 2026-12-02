# ==========================================
# TRANSACTION PARTY FILTER
# ==========================================

selected_parties = ["Inter-Company"]  # Change selection for testing

filtered_df = filter_by_transaction_party(
    df=merged_df,
    selected_party=selected_parties
)

print("\nSELECTED TRANSACTION PARTY")
print(selected_parties)
print("Filtered records:", len(filtered_df))



selected_parties = ["Third party", "Inter-Company"]



