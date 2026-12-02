
ordered_tuples = []

for d in (config["current_period"], config["previous_period"]):
    ordered_tuples.extend([
        (d, "Gross value"),
        (d, "Impairment"),
        (d, "Carrying Amount"),
    ])

# Ensure all expected period and balance-type combinations exist.
# Missing combinations will be populated with zero.
pivot = pivot.reindex(
    columns=pd.MultiIndex.from_tuples(
        ordered_tuples,
        names=[period_col, "Balance Type"]
    ),
    fill_value=0
)
