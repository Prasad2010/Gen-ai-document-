
import pandas as pd


def filter_by_transaction_party(
    df: pd.DataFrame,
    selected_party: str,
    column: str = "Transaction Party"
) -> pd.DataFrame:
    """
    Filter source dataframe by Transaction Party.
    """

    if df is None or df.empty:
        raise ValueError("Input dataframe is empty.")

    if column not in df.columns:
        raise KeyError(
            f"Required column '{column}' not found."
        )

    filtered_df = df.loc[
        df[column]
        .astype("string")
        .str.strip()
        .str.casefold()
        == selected_party.strip().casefold()
    ].copy()

    if filtered_df.empty:
        raise ValueError(
            f"No records found for {selected_party}."
        )

    return filtered_df





Modify test_end_to_end.py
Import the function:



from functions.transaction_party_filter import (
    filter_by_transaction_party
)





For the first test, use Inter-Company.
Before preparing initial_state, add:



selected_party = "Inter-Company"

filtered_df = filter_by_transaction_party(
    merged_df,
    selected_party
)

print("Selected Transaction Party:", selected_party)
print("Filtered records:", len(filtered_df))




Now change just one line in your existing initial state:






initial_state = {
    "raw_data": filtered_df,
    "config": config,
    "dimensions": ["Product", "STAGE", "CTM"],
    "drilldown_dims": [
        "Corporate name (Principal restitution party)"
    ],
    "measure": "Carrying Amount",
    "top_n": 3
}







Next, change your exposure reporting execution.
Replace:




exposure_results = generate_exposure_reports(merged_df)



with





exposure_results = generate_exposure_reports(filtered_df)





print("\nTRANSACTION PARTY DISTRIBUTION")
print(
    merged_df["Transaction Party"]
    .value_counts(dropna=False)
)






