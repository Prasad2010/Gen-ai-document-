
# ==========================================
# LOAD LATEST ANALYSIS RESULT
# ==========================================

if "final_result" in st.session_state:

    # Use freshly generated Streamlit result
    final_result = st.session_state["final_result"]

elif RESULT_FILE.exists():

    # Fall back to previously saved result
    with open(RESULT_FILE, "rb") as file:
        final_result = pickle.load(file)

else:

    final_result = None

if final_result is None:
    st.info("Please select Transaction Party and click Run Analysis.")
    st.stop()
    
