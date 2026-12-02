Find this section (approximately lines 143–165 in your screenshot):








# 3. Validate balance types

expected_types = {"Gross value", "Impairment"}

available_types = set(
    working["Balance Type"]
    .dropna()
    .astype(str)
    .str.strip()
    .unique()
)

missing_types = expected_types - available_types

if missing_types:
    print(
        f"INFO: Balance types absent in current "
        f"filtered dataset: {missing_types}"
    )
    print(
        "These combinations will be reported as zero "
        "where no source records exist."
    )

print("Available balance types:", available_types)










Step 2. Preserve your get_amount() function
Find your existing function around line 231.
Keep this implementation:












def get_amount(reporting_date, balance_type):

    subset = working[
        (working["Closing Date"] == reporting_date)
        & (working["Balance Type"] == balance_type)
    ]

    grouped = subset.groupby(
        index_cols,
        dropna=False,
        sort=False
    )["Amount in K EUR"].sum()

    return grouped.reindex(
        output_index,
        fill_value=0
    ).fillna(0)













Step 3. Preserve the Carrying Amount calculation
Around lines 298–308, keep:











# Current quarter amounts

current_gross = get_amount(
    current_date, "Gross value"
)

current_impairment = get_amount(
    current_date, "Impairment"
)

current_carrying = (
    current_gross + current_impairment
)

# Previous quarter amounts

previous_gross = get_amount(
    previous_date, "Gross value"
)

previous_impairment = get_amount(
    previous_date, "Impairment"
)

previous_carrying = (
    previous_gross + previous_impairment
)








