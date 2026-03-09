import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="FreshMart Retail Dashboard",
    page_icon="📊",
    layout="wide",
)

@st.cache_data
def load_data() -> pd.DataFrame:
    return pd.read_csv("data.csv")


df = load_data()

st.title("📊 FreshMart Retail Dashboard")
st.caption("A multipage data management dashboard built with Streamlit.")

st.markdown(
    """
    **Company:** FreshMart Retail  
    **Purpose:** Monitor product sales and inventory levels across categories.

    Use the sidebar to move between pages:
    - **Sales Overview**
    - **Inventory Manager**
    """
)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Products", df["Product"].nunique())
col2.metric("Categories", df["Category"].nunique())
col3.metric("Total sales", f"${df['Sales'].sum():,.0f}")
col4.metric("Average stock", f"{df['Stock'].mean():.0f}")

st.subheader("Dataset preview")
st.dataframe(df, use_container_width=True)

st.info(
    "This app is designed for deployment on Streamlit Community Cloud after uploading the project to GitHub."
)
