diagnostic = (
    df.groupby(
        ["Closing Date", "Transaction Party", "Balance Type"],
        dropna=False
    )
    .size()
    .reset_index(name="Record Count")
)

print(diagnostic.to_string(index=False))


