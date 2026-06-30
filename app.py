import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Smart Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Smart Sales Analytics Dashboard")

st.markdown("""
### Welcome 👋

Upload your sales dataset (CSV file) to clean, analyze, and visualize your sales data.
""")

uploaded_file = st.file_uploader(
    "📂 Upload your Sales CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        st.success("✅ Dataset uploaded successfully!")

        total_sales = df["Sales"].sum()
        total_profit = df["Profit"].sum()
        total_orders = len(df)
        avg_discount = df["Discount"].mean() * 100

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("💰 Total Sales", f"${total_sales:,.2f}")

        with col2:
            st.metric("💵 Total Profit", f"${total_profit:,.2f}")

        with col3:
            st.metric("📦 Total Orders", f"{total_orders:,}")

        with col4:
            st.metric("🏷️ Average Discount", f"{avg_discount:.2f}%")

        st.divider()

        st.subheader("📄 Dataset Preview")
        st.dataframe(df.head())

        st.subheader("📊 Dataset Information")
        st.write(f"**Rows:** {df.shape[0]}")
        st.write(f"**Columns:** {df.shape[1]}")

        st.subheader("📑 Column Names")
        st.write(df.columns.tolist())

    except Exception as e:
        st.error(f"❌ Error reading the CSV file: {e}")