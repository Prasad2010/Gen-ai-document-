# ==========================================
# ANALYSIS FILTER
# ==========================================

st.subheader("Analysis Filters")

available_parties = [
    "Third party",
    "Inter-Company"
]

selected_parties = st.multiselect(
    "Transaction Party",
    options=available_parties,
    default=available_parties,
    help="Select one or both Transaction Party categories."
)

if not selected_parties:
    st.warning("Please select at least one Transaction Party.")
    st.stop()


# ==========================================
# LOAD PRECOMPUTED RESULTS
# ==========================================

if len(selected_parties) == 2:
    result_filename = "analysis_all.pkl"

elif selected_parties[0] == "Third party":
    result_filename = "analysis_third_party.pkl"

else:
    result_filename = "analysis_inter_company.pkl"


RESULT_FILE = PROJECT_ROOT / "output_data" / result_filename

if not RESULT_FILE.exists():
    st.error(f"Precomputed results not found: {result_filename}")
    st.stop()

with open(RESULT_FILE, "rb") as file:
    final_result = pickle.load(file)

st.caption(
    f"Showing results for: {', '.join(selected_parties)} "
    f"| Records: {final_result.get('filtered_record_count', 0):,}"
)
