# 3. Validate balance types

expected_types = {"Gross value", "Impairment"}

available_types = set(
    working["Balance Type"]
    .dropna()
    .str.strip()
    .str.casefold()
    .unique()
)

missing_types = expected_types - available_types

if missing_types:
    print(
        f"WARNING: Missing balance types: {missing_types}"
    )

    print(
        "Available balance types:",
        available_types
    )




















print("\nTRANSACTION PARTY / BALANCE TYPE CHECK")

print(
    pd.crosstab(
        working["Transaction Party"],
        working["Balance Type"],
        dropna=False
    )
)


