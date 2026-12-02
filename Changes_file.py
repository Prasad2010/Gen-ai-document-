

# ==========================================
# RENDER DASHBOARD
# ==========================================

if "final_result" in st.session_state:

    final_result = st.session_state["final_result"]

    # Render the three independent analysis tabs
    display_dimension("Product", product_tab)
    display_dimension("STAGE", stage_tab)
    display_dimension("CTM", ctm_tab)

else:
    st.info("Please select Transaction Party and click Run Analysis.")










