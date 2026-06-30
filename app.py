import streamlit as st
import pandas as pd
import plotly.express as px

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

        st.sidebar.header("🔍 Filters")

        category = st.sidebar.selectbox(
            "Select Category",
            ["All"] + sorted(df["Category"].unique())
        )

        region = st.sidebar.selectbox(
            "Select Region",
            ["All"] + sorted(df["Region"].unique())
        )

        segment = st.sidebar.selectbox(
            "Select Segment",
            ["All"] + sorted(df["Segment"].unique())
        )

        filtered_df = df.copy()

        if category != "All":
            filtered_df = filtered_df[
                filtered_df["Category"] == category
            ]

        if region != "All":
            filtered_df = filtered_df[
                filtered_df["Region"] == region
            ]

        if segment != "All":
            filtered_df = filtered_df[
                filtered_df["Segment"] == segment
            ]

        st.success("✅ Dataset uploaded successfully!")

        total_sales = filtered_df["Sales"].sum()
        total_profit = filtered_df["Profit"].sum()
        total_orders = len(filtered_df)
        avg_discount = filtered_df["Discount"].mean()

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("💰 Total Sales", f"${total_sales:,.2f}")

        with col2:
            st.metric("💵 Total Profit", f"${total_profit:,.2f}")

        with col3:
            st.metric("📦 Total Orders", total_orders)

        with col4:
            st.metric("🏷️ Average Discount", f"{avg_discount:.2%}")

        st.divider()

        st.subheader("📈 Sales Analysis")

        chart1, chart2 = st.columns(2)

        with chart1:
            sales_category = filtered_df.groupby("Category")["Sales"].sum().reset_index()

            fig1 = px.bar(
                sales_category,
                x="Category",
                y="Sales",
                color="Category",
                title="Sales by Category"
            )

            st.plotly_chart(
                fig1,
                use_container_width=True,
                config={"displayModeBar": False}
            )

        with chart2:
            sales_region = filtered_df.groupby("Region")["Sales"].sum().reset_index()

            fig2 = px.pie(
                sales_region,
                names="Region",
                values="Sales",
                title="Sales by Region"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True,
                config={"displayModeBar": False}
            )

        profit_segment = filtered_df.groupby("Segment")["Profit"].sum().reset_index()

        fig3 = px.bar(
            profit_segment,
            x="Segment",
            y="Profit",
            color="Segment",
            title="Profit by Segment"
        )

        st.plotly_chart(
            fig3,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        st.divider()

        st.subheader("📄 Dataset Preview")
        st.dataframe(filtered_df.head())

        st.subheader("📊 Dataset Information")
        st.write(f"**Rows:** {filtered_df.shape[0]}")
        st.write(f"**Columns:** {filtered_df.shape[1]}")

        st.subheader("📑 Column Names")
        st.write(filtered_df.columns.tolist())

        st.divider()
        st.caption("© 2026 Darsak PS • Smart Sales Analytics Dashboard")

    except Exception as e:
        st.error(f"❌ Error reading the CSV file: {e}")