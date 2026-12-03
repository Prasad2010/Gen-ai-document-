# ==========================================
# LLM GENERATED VARIANCE COMMENTARY
# ==========================================

st.markdown("### Variance Commentary")

llm_commentary = result.get("llm_commentary")

if llm_commentary:

    st.markdown(llm_commentary)

else:

    st.info(
        "Commentary is not available for this dimension."
    )











from functions.commentary_agent import (
    generate_variance_commentary
)











    "llm_commentary_generation": {
        "status": "PENDING",
        "execution_time": None,
        "error": None
    }











# ==========================================
# STEP 4: GENERATE LLM COMMENTARY
# ==========================================

llm_commentary = None

if commentary_json is not None:

    try:
        llm_commentary = execute_step(
            "llm_commentary_generation",
            lambda: generate_variance_commentary(
                commentary_json
            )
        )

        print(
            f"{dimension}: LLM commentary generated successfully"
        )

    except Exception as e:

        # Preserve the completed analysis even if LLM fails
        llm_commentary = None

        print(
            f"{dimension}: LLM commentary failed: {e}"
        )














"llm_commentary": llm_commentary,










st.markdown("### 4. LLM Generated Commentary")

llm_commentary = result.get("llm_commentary")

if llm_commentary:
    st.markdown(llm_commentary)
else:
    st.info("LLM commentary is not available.")












