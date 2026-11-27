
import streamlit as st

st.set_page_config(
    page_title="AlgoAnalyzer",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Algorithm Complexity Analysis System")

st.write(
    "Welcome! This platform helps users understand, "
    "analyze, compare and visualize algorithms."
)

st.success("Your website is running successfully!")

st.subheader("Project Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Sorting Algorithms", "4")

with col2:
    st.metric("Searching Algorithms", "2")

with col3:
    st.metric("Analysis Modules", "4")

st.divider()

st.subheader("Welcome to AlgoAnalyzer")

st.write("""
Use this platform to:
- Manage datasets
- Visualize sorting and searching algorithms
- Get algorithm recommendations
- Compare algorithm performance
- Understand Big-O complexity
""")
