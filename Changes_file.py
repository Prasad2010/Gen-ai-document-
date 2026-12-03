
# 3. Run all three analyses before saving

prepared_results = {}

for filename, parties in selections.items():

    print(f"\nPreparing: {filename}")
    print(f"Selected parties: {parties}")

    result = run_analysis(
        merged_df=merged_df,
        selected_parties=parties,
        save_result=False
    )

    # Store selection details
    result["selected_parties"] = parties

    result["filtered_record_count"] = len(
        merged_df[
            merged_df["Transaction Party"]
            .astype("string")
            .str.strip()
            .str.casefold()
            .isin([p.casefold() for p in parties])
        ]
    )

    prepared_results[filename] = result

    print(
        f"Analysis completed. "
        f"Records: {result['filtered_record_count']:,}"
    )


# 4. Save only after all three analyses complete

for filename, result in prepared_results.items():

    output_file = OUTPUT_DIR / filename

    with open(output_file, "wb") as file:
        pickle.dump(result, file)

    print(f"Saved: {output_file}")


print("\nALL THREE DASHBOARD DATASETS PREPARED SUCCESSFULLY")
