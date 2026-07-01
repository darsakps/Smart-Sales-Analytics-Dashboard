import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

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
    "📂 Upload your Sales CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    try:

        df = pd.read_csv(uploaded_file)
        df.columns = df.columns.str.strip()

        st.sidebar.header("🔍 Dashboard Filters")

        category = st.sidebar.selectbox(
            "Category",
            ["All"] + sorted(df["Category"].unique())
        )

        region = st.sidebar.selectbox(
            "Region",
            ["All"] + sorted(df["Region"].unique())
        )

        segment = st.sidebar.selectbox(
            "Segment",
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
            st.metric(
                "💰 Total Sales",
                f"${total_sales:,.2f}"
            )

        with col2:
            st.metric(
                "💵 Total Profit",
                f"${total_profit:,.2f}"
            )

        with col3:
            st.metric(
                "📦 Total Orders",
                total_orders
            )

        with col4:
            st.metric(
                "🏷️ Average Discount",
                f"{avg_discount:.2%}"
            )

        st.divider()
        st.subheader("📈 Sales Analysis")

        chart1, chart2 = st.columns(2)

        with chart1:

            sales_category = (
                filtered_df.groupby("Category")["Sales"]
                .sum()
                .reset_index()
            )

            fig1 = px.bar(
                sales_category,
                x="Category",
                y="Sales",
                color="Category",
                title="Sales by Category",
                color_discrete_sequence=px.colors.qualitative.Set2
            )

            fig1.update_layout(
                template="plotly_dark",
                title_x=0.5
            )

            st.plotly_chart(
                fig1,
                use_container_width=True,
                config={"displayModeBar": False}
            )

        
        with chart2:

            sales_region = (
                filtered_df.groupby("Region")["Sales"]
                .sum()
                .reset_index()
            )

            fig2 = px.pie(
                sales_region,
                names="Region",
                values="Sales",
                title="Sales by Region",
                hole=0.4
            )

            fig2.update_layout(
                template="plotly_dark",
                title_x=0.5
            )

            st.plotly_chart(
                fig2,
                use_container_width=True,
                config={"displayModeBar": False}
            )


        profit_segment = (
            filtered_df.groupby("Segment")["Profit"]
            .sum()
            .reset_index()
        )

        fig3 = px.bar(
            profit_segment,
            x="Segment",
            y="Profit",
            color="Segment",
            title="Profit by Segment",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )

        fig3.update_layout(
            template="plotly_dark",
            title_x=0.5
        )

        st.plotly_chart(
            fig3,
            use_container_width=True,
            config={"displayModeBar": False}
        )


        st.subheader("📊 Profit vs Sales")

        fig4 = px.scatter(
            filtered_df,
            x="Sales",
            y="Profit",
            color="Category",
            hover_data=["Sub-Category"],
            title="Profit vs Sales Relationship"
        )

        fig4.update_layout(
            template="plotly_dark",
            title_x=0.5
        )

        st.plotly_chart(
            fig4,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        st.divider()
       
        st.subheader("📉 Correlation Heatmap")

        corr = filtered_df[
            ["Sales", "Profit", "Quantity", "Discount"]
        ].corr()

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.heatmap(
            corr,
            annot=True,
            cmap="Blues",
            linewidths=0.5,
            ax=ax
        )

        st.pyplot(fig)

        st.divider()

        st.subheader("🏆 Top 10 Products by Sales")

        top_products = (
            filtered_df.groupby("Sub-Category")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        fig5 = px.bar(
            top_products,
            x="Sales",
            y="Sub-Category",
            orientation="h",
            color="Sales",
            title="Top 10 Product Categories by Sales",
            color_continuous_scale="Blues"
        )

        fig5.update_layout(
            template="plotly_dark",
            title_x=0.5
        )

        st.plotly_chart(
            fig5,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        st.divider()

        st.subheader("🏙️ Top 10 Cities by Sales")

        top_cities = (
            filtered_df.groupby("City")["Sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        fig6 = px.bar(
            top_cities,
            x="Sales",
            y="City",
            orientation="h",
            color="Sales",
            title="Top 10 Cities by Sales",
            color_continuous_scale="Viridis"
        )

        fig6.update_layout(
            template="plotly_dark",
            title_x=0.5
        )

        st.plotly_chart(
            fig6,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        st.divider()
       
        st.subheader("📊 Category-wise Profit Margin")

        profit_margin = (
            filtered_df.groupby("Category")[["Sales", "Profit"]]
            .sum()
            .reset_index()
        )

        profit_margin["Profit Margin (%)"] = (
            profit_margin["Profit"] /
            profit_margin["Sales"] * 100
        )

        fig7 = px.bar(
            profit_margin,
            x="Category",
            y="Profit Margin (%)",
            color="Category",
            title="Profit Margin by Category",
            color_discrete_sequence=px.colors.qualitative.Set2
        )

        fig7.update_layout(
            template="plotly_dark",
            title_x=0.5
        )

        st.plotly_chart(
            fig7,
            use_container_width=True,
            config={"displayModeBar": False}
        )

        st.divider()


        st.subheader("💡 Dashboard Insights")

        best_category = (
            filtered_df.groupby("Category")["Sales"]
            .sum()
            .idxmax()
        )

        best_region = (
            filtered_df.groupby("Region")["Profit"]
            .sum()
            .idxmax()
        )

        highest_profit = filtered_df["Profit"].max()

        st.info(f"""
📌 Highest Sales Category: **{best_category}**

🌍 Most Profitable Region: **{best_region}**

💰 Highest Single Order Profit: **${highest_profit:,.2f}**

📦 Total Orders: **{len(filtered_df)}**
""")

        st.divider()

        st.subheader("📥 Export Filtered Dataset")

        csv = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📄 Download Filtered CSV",
            data=csv,
            file_name="filtered_sales_data.csv",
            mime="text/csv"
        )

        st.divider()


        st.subheader("📄 Dataset Preview")

        st.dataframe(filtered_df.head())

        st.subheader("📊 Dataset Information")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Rows", filtered_df.shape[0])

        with col2:
            st.metric("Columns", filtered_df.shape[1])

        st.subheader("📑 Column Names")

        st.write(filtered_df.columns.tolist())

        st.divider()

        st.caption("© 2026 Darsak PS • Smart Sales Analytics Dashboard")

    except Exception as e:
        st.error(f"❌ Error: {e}")