import pandas as pd
import streamlit as st

st.set_page_config(page_title="Inventory Manager", page_icon="📦", layout="wide")

@st.cache_data
def load_data() -> pd.DataFrame:
    return pd.read_csv("data.csv")


df = load_data()

st.title("📦 Inventory Manager")
st.write("Track current stock and identify low-stock products.")

threshold = st.slider("Show products with stock lower than", min_value=0, max_value=200, value=100, step=5)

low_stock = df[df["Stock"] < threshold].sort_values("Stock")

col1, col2, col3 = st.columns(3)
col1.metric("Low-stock items", len(low_stock))
col2.metric("Minimum stock", int(df["Stock"].min()))
col3.metric("Maximum stock", int(df["Stock"].max()))

st.subheader("Low-stock products")
st.dataframe(low_stock[["Product", "Category", "Stock", "Supplier"]], use_container_width=True)

st.subheader("Stock by product")
stock_chart = df.groupby("Product", as_index=False)["Stock"].sum().set_index("Product")
st.bar_chart(stock_chart)

st.subheader("Demo stock update")
product_name = st.selectbox("Select product", sorted(df["Product"].unique().tolist()))
new_stock = st.number_input("New stock value", min_value=0, step=1, value=50)

if st.button("Update stock"):
    st.success(f"Demo update saved: {product_name} stock changed to {new_stock}.")
    st.caption("This is a front-end demonstration only. The CSV file is not permanently modified.")
