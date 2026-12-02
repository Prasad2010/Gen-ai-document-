
import pickle
from pathlib import Path
import pandas as pd
import yaml

from orchestration.workflow import workflow
from reporting.exposure_reporting_pipeline import (
    generate_exposure_reports
)
from functions.transaction_party_filter import (
    filter_by_transaction_party
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def run_analysis(merged_df, selected_parties):

    # 1. Filter source data
    filtered_df = filter_by_transaction_party(
        df=merged_df,
        selected_party=selected_parties
    )

    # 2. Load configuration
    config_path = PROJECT_ROOT / "config" / "config.yaml"

    with open(config_path, "r") as file:
        config = yaml.safe_load(file)

    # 3. Prepare graph state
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

    # 4. Execute complete Agentic workflow
    final_result = workflow.invoke(initial_state)

    # 5. Generate exposure reports
    exposure_results = generate_exposure_reports(filtered_df)

    final_result["exposure_reports"] = exposure_results

    # 6. Store selection details
    final_result["selected_parties"] = selected_parties
    final_result["filtered_record_count"] = len(filtered_df)

    # 7. Save dashboard output
    output_dir = PROJECT_ROOT / "output_data"
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "latest_run.pkl"

    with open(output_file, "wb") as file:
        pickle.dump(final_result, file)

    return final_result












3. Update app.py — add the Transaction Party filter
At the top of app.py, add:




from functions.run_analysis import run_analysis






PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = PROJECT_ROOT / "output_data" / "merged_df.csv"

merged_df = pd.read_csv(DATA_FILE)



















# ==========================================
# TRANSACTION PARTY FILTER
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

st.caption(
    f"Selected Transaction Party: {', '.join(selected_parties)}"
)

if st.button("Run Analysis", type="primary"):

    if not selected_parties:
        st.warning("Please select at least one Transaction Party.")

    else:
        try:
            with st.spinner(
                "Running complete Agentic Variance Analysis..."
            ):

                final_result = run_analysis(
                    merged_df=merged_df,
                    selected_parties=selected_parties
                )

                st.session_state["final_result"] = final_result

            st.success("Analysis completed successfully!")

        except Exception as e:
            st.error(f"Analysis failed: {e}")
















if "final_result" in st.session_state:

    final_result = st.session_state["final_result"]

else:

    if RESULT_FILE.exists():

        with open(RESULT_FILE, "rb") as file:
            final_result = pickle.load(file)

    else:
        final_result = None
















if final_result is not None:

    # Existing validation dashboard
    # Existing dimension results
    # Existing commentary
    # Existing STG report
    # Existing CTM report

    pass

else:
    st.info("Select Transaction Party and click Run Analysis.")



    
