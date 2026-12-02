print("\n===== PARTY / BALANCE TYPE DISTRIBUTION =====")

print(
    pd.crosstab(
        [
            df["Closing Date"],
            df["Transaction Party"]
        ],
        df["Balance Type"],
        margins=True
    )
)
