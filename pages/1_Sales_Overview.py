import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sales Overview", page_icon="📈", layout="wide")

@st.cache_data
def load_data() -> pd.DataFrame:
    return pd.read_csv("data.csv")


df = load_data()

st.title("📈 Sales Overview")
st.write("Analyze product sales with category filters and monthly summaries.")

categories = sorted(df["Category"].unique().tolist())
selected_category = st.selectbox("Select category", ["All"] + categories)

filtered_df = df.copy()
if selected_category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == selected_category]

col1, col2, col3 = st.columns(3)
col1.metric("Filtered sales", f"${filtered_df['Sales'].sum():,.0f}")
col2.metric("Average sale", f"${filtered_df['Sales'].mean():,.2f}")
col3.metric("Products shown", filtered_df["Product"].nunique())

st.subheader("Sales table")
st.dataframe(filtered_df, use_container_width=True)

st.subheader("Sales by product")
product_sales = (
    filtered_df.groupby("Product", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
    .set_index("Product")
)
st.bar_chart(product_sales)

st.subheader("Sales by month")
month_order = ["January", "February", "March", "April", "May", "June"]
monthly_sales = (
    filtered_df.groupby("Month", as_index=False)["Sales"]
    .sum()
)
monthly_sales["Month"] = pd.Categorical(monthly_sales["Month"], categories=month_order, ordered=True)
monthly_sales = monthly_sales.sort_values("Month").set_index("Month")
st.line_chart(monthly_sales)
