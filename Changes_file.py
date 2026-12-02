1. Update transaction_party_filter.py
Replace the existing function with this complete implementation:


import pandas as pd


def filter_by_transaction_party(
    df: pd.DataFrame,
    selected_party: list[str],
    column: str = "Transaction Party"
) -> pd.DataFrame:
    """
    Filter source DataFrame by selected Transaction Party values.
    Supports Third party, Inter-Company, or both.
    """

    if df is None or df.empty:
        raise ValueError("Input dataframe is empty.")

    if column not in df.columns:
        raise KeyError(f"Required column '{column}' not found.")

    if not selected_party:
        raise ValueError("Please select at least one Transaction Party.")

    selected_values = [
        value.strip().casefold()
        for value in selected_party
    ]

    filtered_df = df.loc[
        df[column]
        .astype("string")
        .str.strip()
        .str.casefold()
        .isin(selected_values)
    ].copy()

    if filtered_df.empty:
        raise ValueError(
            f"No records found for {selected_party}."
        )

    return filtered_df











2. Add the filter to app.py
First, add this import alongside your other imports:







from functions.transaction_party_filter import (
    filter_by_transaction_party
)









Then, immediately after loading your original input DataFrame, add:









# ==========================================
# TRANSACTION PARTY FILTER
# ==========================================

st.subheader("Analysis Filters")

available_parties = ["Third party", "Inter-Company"]

selected_parties = st.multiselect(
    "Transaction Party",
    options=available_parties,
    default=available_parties,
    help="Select one or both Transaction Party categories."
)

if not selected_parties:
    st.warning("Please select at least one Transaction Party.")
    st.stop()

# Apply filter to source data
filtered_df = filter_by_transaction_party(
    df=merged_df,
    selected_party=selected_parties
)

st.caption(
    f"Records selected: {len(filtered_df):,} "
    f"| Transaction Party: {', '.join(selected_parties)}"
)









3. Important: Connect the filtered DataFrame to your existing workflow
This is the most important part.
Wherever your app.py currently calls the Agentic workflow using:
change the input argument to:

merged_df to





filtered_df














