from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)


# =====================================================
# 2. LOAD DATA
# =====================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "processed"


@st.cache_data
def load_data():

    files = [
        DATA_DIR / "train.csv",
        DATA_DIR / "val.csv",
        DATA_DIR / "test.csv"
    ]

    dataframes = [pd.read_csv(file) for file in files]

    df = pd.concat(dataframes, ignore_index=True)

    # Convert numeric columns
    numeric_columns = [
        "SeniorCitizen",
        "tenure",
        "MonthlyCharges",
        "TotalCharges",
        "Churn"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


df = load_data()


# =====================================================
# 3. DASHBOARD HEADER
# =====================================================

st.title("📊 Customer Churn Analysis Dashboard")

st.markdown(
    """
    ### Telco Customer Churn Analysis

    An interactive dashboard to explore customer behavior,
    churn patterns, contracts, services, and payment methods.
    """
)

st.divider()


# =====================================================
# 4. SIDEBAR FILTERS
# =====================================================

st.sidebar.header("Dashboard Filters")

contract_options = sorted(df["Contract"].dropna().unique())

selected_contracts = st.sidebar.multiselect(
    "Contract Type",
    contract_options,
    default=contract_options
)

internet_options = sorted(df["InternetService"].dropna().unique())

selected_internet = st.sidebar.multiselect(
    "Internet Service",
    internet_options,
    default=internet_options
)

payment_options = sorted(df["PaymentMethod"].dropna().unique())

selected_payments = st.sidebar.multiselect(
    "Payment Method",
    payment_options,
    default=payment_options
)

min_tenure = int(df["tenure"].min())
max_tenure = int(df["tenure"].max())

tenure_range = st.sidebar.slider(
    "Customer Tenure (Months)",
    min_tenure,
    max_tenure,
    (min_tenure, max_tenure)
)


# =====================================================
# 5. APPLY FILTERS
# =====================================================

filtered_df = df[
    (df["Contract"].isin(selected_contracts))
    & (df["InternetService"].isin(selected_internet))
    & (df["PaymentMethod"].isin(selected_payments))
    & (df["tenure"].between(tenure_range[0], tenure_range[1]))
].copy()


if filtered_df.empty:

    st.warning("No customers match the selected filters.")

    st.stop()


# =====================================================
# 6. KPI CALCULATIONS
# =====================================================

total_customers = len(filtered_df)

churned_customers = int(
    (filtered_df["Churn"] == 1).sum()
)

retained_customers = int(
    (filtered_df["Churn"] == 0).sum()
)

churn_rate = (
    churned_customers / total_customers * 100
)


# =====================================================
# 7. KPI CARDS
# =====================================================

st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col2.metric(
    "Churned Customers",
    f"{churned_customers:,}"
)

col3.metric(
    "Retained Customers",
    f"{retained_customers:,}"
)

col4.metric(
    "Churn Rate",
    f"{churn_rate:.2f}%"
)

st.divider()


# =====================================================
# 8. CHURN DISTRIBUTION
# =====================================================

st.subheader("Customer Churn Distribution")

churn_data = (
    filtered_df["Churn"]
    .map({0: "Retained", 1: "Churned"})
    .value_counts()
    .reset_index()
)

churn_data.columns = ["Customer Status", "Count"]

fig_churn = px.pie(
    churn_data,
    names="Customer Status",
    values="Count",
    hole=0.45,
    title="Retained vs Churned Customers"
)

st.plotly_chart(
    fig_churn,
    use_container_width=True
)

st.divider()


# =====================================================
# 9. CHURN BY CONTRACT
# =====================================================

st.subheader("Churn Rate by Contract Type")

contract_data = (
    filtered_df.groupby("Contract")
    .agg(
        Total_Customers=("Churn", "count"),
        Churned_Customers=("Churn", "sum")
    )
    .reset_index()
)

contract_data["Churn_Rate"] = (
    contract_data["Churned_Customers"]
    / contract_data["Total_Customers"] * 100
)

fig_contract = px.bar(
    contract_data,
    x="Contract",
    y="Churn_Rate",
    text="Churn_Rate",
    color="Contract",
    title="Churn Rate Across Contract Types",
    labels={
        "Churn_Rate": "Churn Rate (%)",
        "Contract": "Contract Type"
    }
)

fig_contract.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

st.plotly_chart(
    fig_contract,
    use_container_width=True
)

st.divider()


# =====================================================
# 10. CHURN BY PAYMENT METHOD
# =====================================================

st.subheader("Churn Rate by Payment Method")

payment_data = (
    filtered_df.groupby("PaymentMethod")
    .agg(
        Total_Customers=("Churn", "count"),
        Churned_Customers=("Churn", "sum")
    )
    .reset_index()
)

payment_data["Churn_Rate"] = (
    payment_data["Churned_Customers"]
    / payment_data["Total_Customers"] * 100
)

fig_payment = px.bar(
    payment_data,
    x="PaymentMethod",
    y="Churn_Rate",
    color="PaymentMethod",
    title="Churn Rate by Payment Method",
    labels={
        "PaymentMethod": "Payment Method",
        "Churn_Rate": "Churn Rate (%)"
    }
)

st.plotly_chart(
    fig_payment,
    use_container_width=True
)

st.divider()


# =====================================================
# 11. CUSTOMER TENURE ANALYSIS
# =====================================================

st.subheader("Customer Tenure Analysis")

fig_tenure = px.histogram(
    filtered_df,
    x="tenure",
    color=filtered_df["Churn"].map({
        0: "Retained",
        1: "Churned"
    }),
    barmode="overlay",
    nbins=30,
    title="Customer Tenure Distribution",
    labels={
        "tenure": "Tenure (Months)",
        "color": "Customer Status"
    }
)

st.plotly_chart(
    fig_tenure,
    use_container_width=True
)

st.divider()


# =====================================================
# 12. MONTHLY CHARGES ANALYSIS
# =====================================================

st.subheader("Monthly Charges Analysis")

fig_charges = px.box(
    filtered_df,
    x=filtered_df["Churn"].map({
        0: "Retained",
        1: "Churned"
    }),
    y="MonthlyCharges",
    color=filtered_df["Churn"].map({
        0: "Retained",
        1: "Churned"
    }),
    title="Monthly Charges by Customer Status",
    labels={
        "x": "Customer Status",
        "MonthlyCharges": "Monthly Charges"
    }
)

st.plotly_chart(
    fig_charges,
    use_container_width=True
)
# =====================================================
# SERVICE AND CUSTOMER SEGMENT ANALYSIS
# =====================================================

st.divider()

col1, col2 = st.columns(2)


# =====================================================
# 13. CHURN BY INTERNET SERVICE
# =====================================================

with col1:

    st.subheader("Churn Rate by Internet Service")

    internet_data = (
        filtered_df.groupby("InternetService")
        .agg(
            Total_Customers=("Churn", "size"),
            Churned_Customers=("Churn", "sum")
        )
        .reset_index()
    )

    internet_data["Churn_Rate"] = (
        internet_data["Churned_Customers"]
        / internet_data["Total_Customers"] * 100
    )

    fig_internet = px.bar(
        internet_data,
        x="InternetService",
        y="Churn_Rate",
        text="Churn_Rate",
        title="Churn Rate by Internet Service",
        labels={
            "InternetService": "Internet Service",
            "Churn_Rate": "Churn Rate (%)"
        }
    )

    fig_internet.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig_internet,
        use_container_width=True
    )


# =====================================================
# 14. CHURN BY CUSTOMER SEGMENT
# =====================================================

with col2:

    st.subheader("Churn Rate by Customer Segment")

    segment_df = filtered_df.copy()

    segment_df["Customer Segment"] = (
        segment_df["SeniorCitizen"]
        .map({
            0: "Non-Senior",
            1: "Senior Citizen"
        })
    )

    segment_data = (
        segment_df.groupby("Customer Segment")
        .agg(
            Total_Customers=("Churn", "size"),
            Churned_Customers=("Churn", "sum")
        )
        .reset_index()
    )

    segment_data["Churn_Rate"] = (
        segment_data["Churned_Customers"]
        / segment_data["Total_Customers"] * 100
    )

    fig_segment = px.bar(
        segment_data,
        x="Customer Segment",
        y="Churn_Rate",
        text="Churn_Rate",
        title="Churn Rate by Customer Segment",
        labels={
            "Customer Segment": "Customer Segment",
            "Churn_Rate": "Churn Rate (%)"
        }
    )

    fig_segment.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    st.plotly_chart(
        fig_segment,
        use_container_width=True
    )
# =====================================================
# KEY BUSINESS INSIGHTS
# =====================================================

def get_highest_churn_category(data, category_column):

    summary = (
        data.groupby(category_column, dropna=False)
        .agg(
            Total_Customers=("Churn", "size"),
            Churned_Customers=("Churn", "sum")
        )
        .reset_index()
    )

    summary["Churn_Rate"] = (
        summary["Churned_Customers"]
        / summary["Total_Customers"] * 100
    )

    highest = summary.loc[summary["Churn_Rate"].idxmax()]

    category_value = highest[category_column]

    if pd.isna(category_value):
        category_value = "Unknown"

    return (
        str(category_value),
        float(highest["Churn_Rate"]),
        int(highest["Total_Customers"])
    )


# Calculate insights using filtered data

highest_contract = get_highest_churn_category(
    filtered_df, "Contract"
)

highest_payment = get_highest_churn_category(
    filtered_df, "PaymentMethod"
)

highest_internet = get_highest_churn_category(
    filtered_df, "InternetService"
)


st.divider()

st.subheader("💡 Key Business Insights")

st.caption(
    "Automatically generated insights based on the currently selected filters."
)

col1, col2, col3 = st.columns(3)


with col1:

    st.markdown("**Highest Churn Contract**")

    st.metric(
        label="Contract Type",
        value=highest_contract[0]
    )

    st.write(f"Churn Rate: {highest_contract[1]:.2f}%")

    st.caption(
        f"Customers in this group: {highest_contract[2]:,}"
    )


with col2:

    st.markdown("**Highest Churn Payment Method**")

    st.metric(
        label="Payment Method",
        value=highest_payment[0]
    )

    st.write(f"Churn Rate: {highest_payment[1]:.2f}%")

    st.caption(
        f"Customers in this group: {highest_payment[2]:,}"
    )


with col3:

    st.markdown("**Highest Churn Internet Service**")

    st.metric(
        label="Internet Service",
        value=highest_internet[0]
    )

    st.write(f"Churn Rate: {highest_internet[1]:.2f}%")

    st.caption(
        f"Customers in this group: {highest_internet[2]:,}"
    )

st.info(
    "These insights show associations in the selected customer data. "
    "They do not establish that a contract, payment method, or service "
    "causes customer churn."
)

# =====================================================
# =====================================================
# DATA TABLE AND EXPORT
# =====================================================

with st.expander("View Customer Data"):

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    # Prepare filtered data for download
    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📥 Download Filtered Data",
        data=csv_data,
        file_name="customer_churn_filtered.csv",
        mime="text/csv",
        key="download_filtered_data"
    )
# =====================================================

with st.expander("View Customer Data"):

    st.dataframe(
        filtered_df,
        use_container_width=True
    )


# =====================================================
# 14. FOOTER
# =====================================================

st.divider()

st.caption(
    "Customer Churn Prediction & MLOps on AWS | "
    "Data Analysis Dashboard"
)