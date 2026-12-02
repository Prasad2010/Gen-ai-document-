print("\nFINAL EXPOSURE REPORT VALIDATION")
print("Report shape:", result.shape)
print("Null values:", result.isna().sum().sum())
print("Total numeric values:", result.select_dtypes(
    include="number"
).shape[1])
