print("\n===== BALANCE TYPE DIAGNOSTICS =====")

print("Current date:", current_date)
print("Previous date:", previous_date)

print("\nAvailable dates:")
print(sorted(working["Closing Date"].dropna().unique()))

print("\nBalance types by reporting date:")
print(
    working.groupby(
        ["Closing Date", "Balance Type"],
        dropna=False
    )["Amount in K EUR"].agg(["count", "sum"])
)
