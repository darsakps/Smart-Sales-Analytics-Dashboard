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

        st.subheader("📄 Dataset Preview")
        st.dataframe(df.head())

        st.subheader("📊 Dataset Information")
        st.write(f"**Rows:** {df.shape[0]}")
        st.write(f"**Columns:** {df.shape[1]}")

        st.subheader("📑 Column Names")
        st.write(df.columns.tolist())

        st.success("✅ Dataset uploaded successfully!")

    except Exception as e:
        st.error(f"❌ Error reading the CSV file: {e}")