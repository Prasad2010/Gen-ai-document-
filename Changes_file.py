print("\n===== FILTERED SUBSET DIAGNOSTICS =====")

print("Classification column:", classification_col)

print("\nClassification distribution:")
print(df[classification_col].value_counts(dropna=False))

print("\nFiltered subset shape:", subset.shape)

print("\nTransaction Party distribution:")
print(subset["Transaction Party"].value_counts(dropna=False))

print("\nBalance Type distribution:")
print(subset["Balance Type"].value_counts(dropna=False))

print("\nTransaction Party vs Balance Type:")
print(
    subset.groupby(
        ["Transaction Party", "Balance Type"],
        dropna=False
    ).size().unstack(fill_value=0)
)
