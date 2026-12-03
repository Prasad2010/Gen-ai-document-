if save_result:

    output_dir = PROJECT_ROOT / "output_data"
    output_dir.mkdir(parents=True, exist_ok=True)

    filename = output_name or "latest_run.pkl"
    output_file = output_dir / filename

    with open(output_file, "wb") as file:
        pickle.dump(final_result, file)






Prepare Dashboard data









import pandas as pd
import pickle
from pathlib import Path

from functions.run_analysis import run_analysis

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_FILE = PROJECT_ROOT / "output_data" / "merged_df.csv"
OUTPUT_DIR = PROJECT_ROOT / "output_data"

# 1. Load source data
merged_df = pd.read_csv(DATA_FILE)

# 2. Define the three populations
selections = {
    "analysis_all.pkl": [
        "Third party",
        "Inter-Company"
    ],
    "analysis_third_party.pkl": [
        "Third party"
    ],
    "analysis_inter_company.pkl": [
        "Inter-Company"
    ]
}

# 3. Run and save each analysis
for filename, parties in selections.items():

    print(f"\nPreparing: {filename}")

    result = run_analysis(
        merged_df=merged_df,
        selected_parties=parties,
        save_result=False
    )

    result["selected_parties"] = parties
    result["filtered_record_count"] = len(
        merged_df[
            merged_df["Transaction Party"].astype("string")
            .str.strip()
            .str.casefold()
            .isin([p.casefold() for p in parties])
        ]
    )

    output_file = OUTPUT_DIR / filename

    with open(output_file, "wb") as file:
        pickle.dump(result, file)

    print(f"Saved: {output_file}")

print("\nALL THREE DASHBOARD DATASETS PREPARED")


