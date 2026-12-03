st.subheader("Analysis Filters")

available_parties = [
    "Third party",
    "Inter-Company"
]

selected_parties = st.multiselect(
    "Transaction Party",
    options=available_parties,
    default=available_parties,
    help="Select one or both Transaction Party categories.",
    key="transaction_party_filter"
)

if not selected_parties:
    st.warning("Please select at least one Transaction Party.")
    st.stop()
