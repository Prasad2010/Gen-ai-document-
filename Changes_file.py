# ==========================================
# VARIANCE COMMENTARY
# ==========================================

st.markdown("### Variance Commentary")

llm_commentary = result.get("llm_commentary")

if llm_commentary and str(llm_commentary).strip():
    st.markdown(llm_commentary)
else:
    st.info(
        "LLM commentary is not available for this dimension."
    )











with st.expander("LLM Debug Information"):

    st.write("Available result keys:")
    st.write(list(result.keys()))

    st.write("LLM commentary:")
    st.write(llm_commentary)

    st.write("LLM step status:")
    st.write(
        result.get("step_results", {}).get(
            "llm_commentary_generation"
        )
    )
















