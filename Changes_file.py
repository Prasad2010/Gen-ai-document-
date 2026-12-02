print("\n===== ATTRIBUTION DATA CHECK =====")
print("Filtered dataframe:", len(filtered_df))
print("Attribution dataframe:", len(attribution_data))
print(
    "Attribution Transaction Party distribution:"
)
print(attribution_data["Transaction Party"].value_counts(dropna=False))
