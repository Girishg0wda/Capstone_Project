import streamlit as st

st.set_page_config(
    page_title="Bluestock Mutual Fund Analytics",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

 
# Custom CSS
 

st.markdown("""
<style>

.main {
    background-color:#f8f9fa;
}

.big-font{
    font-size:36px;
    font-weight:bold;
    color:#1f77b4;
}

.metric{
    background:#ffffff;
    padding:20px;
    border-radius:10px;
    box-shadow:0px 2px 8px rgba(0,0,0,0.15);
}

</style>
""", unsafe_allow_html=True)

 
# Title
 

st.markdown(
    '<p class="big-font"> Bluestock Mutual Fund Analytics & Investment Intelligence</p>',
    unsafe_allow_html=True
)

st.write(
"""
Welcome to the Mutual Fund Analytics Platform.

This application provides:

-  Executive Dashboard
-  Fund Performance Analytics
-  Recommendation Engine
-  Risk Analytics
-  Fund Explorer

Use the navigation menu on the left to explore the application.
"""
)

st.divider()


# KPI Cards


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Selected Funds",
        "40"
    )

with col2:
    st.metric(
        "NAV Records",
        "84,015"
    )

with col3:
    st.metric(
        "Transactions",
        "50,000"
    )

with col4:
    st.metric(
        "Dashboards",
        "4"
    )

st.divider()

st.subheader("Project Highlights")

st.markdown("""
- Automated ETL Pipeline
- SQLite Data Warehouse
- Performance Analytics
- Recommendation Engine
- Risk Metrics (VaR & CVaR)
- Interactive Streamlit Dashboard
- Power BI Dashboard
""")

st.success("Select a page from the left sidebar to begin.")