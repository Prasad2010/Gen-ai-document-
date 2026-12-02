balance_types = ["Gross value", "Impairment", "Carrying Amount"]

for bal in balance_types:

    col_new = (date_new, bal)
    col_old = (date_old, bal)

    # Get values safely.
    # If a balance type is missing, treat it as zero.

    new_values = (
        pivot_df[col_new]
        if col_new in pivot_df.columns
        else pd.Series(0.0, index=pivot_df.index)
    )

    old_values = (
        pivot_df[col_old]
        if col_old in pivot_df.columns
        else pd.Series(0.0, index=pivot_df.index)
    )

    new_values = pd.to_numeric(
        new_values, errors="coerce"
    ).fillna(0)

    old_values = pd.to_numeric(
        old_values, errors="coerce"
    ).fillna(0)

    # ----- Absolute Variation -----

    abs_series = new_values - old_values

    abs_vars[("Absolute Variation", bal)] = abs_series

    # ----- Percentage Variation -----

    with np.errstate(divide="ignore", invalid="ignore"):

        pct_series = np.where(
            old_values == 0,
            np.nan,
            (abs_series / np.abs(old_values)) * 100
        )

    pct_vars[("Percentage Variation", bal)] = pd.Series(
        pct_series,
        index=pivot_df.index,
        name=("Percentage Variation", bal)
    )
