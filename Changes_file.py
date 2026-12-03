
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


def run_analysis(
    merged_df,
    selected_parties,
    save_result=True,
    output_name=None
):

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

    # 7. Save dashboard output (optional)
    if save_result:

        output_dir = PROJECT_ROOT / "output_data"
        output_dir.mkdir(parents=True, exist_ok=True)

        filename = output_name or "latest_run.pkl"
        output_file = output_dir / filename

        with open(output_file, "wb") as file:
            pickle.dump(final_result, file)

    return final_result
    
