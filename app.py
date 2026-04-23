import streamlit as st
import pandas as pd
import numpy as np
import random
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Bank Product Analysis", layout="wide")

st.title("💰 Saving vs Loan Product Performance Analysis")

# -------------------------------
# 1. DATA LOADING (UPLOAD + DEFAULT)
# -------------------------------
st.sidebar.header("📂 Upload Dataset")

uploaded_file = st.sidebar.file_uploader("Upload CSV file", type=["csv"])

def generate_default_data():
    num_rows = 100
    dates = pd.date_range(start='2025-01-01', end='2025-12-31', periods=num_rows)
    product_types = [random.choice(['Savings', 'Loan']) for _ in range(num_rows)]
    amounts = [random.randint(1000, 50000) for _ in range(num_rows)]

    df = pd.DataFrame({
        'Transaction_Date': dates,
        'Product_Type': product_types,
        'Amount': amounts
    })

    df['Profit'] = df.apply(lambda x: x['Amount'] * 0.05 if x['Product_Type'] == 'Loan' else -(x['Amount'] * 0.02), axis=1)
    df['Risk_Score'] = df['Product_Type'].apply(lambda x: random.randint(5, 10) if x == 'Loan' else 1)

    return df

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df['Transaction_Date'] = pd.to_datetime(df['Transaction_Date'])
else:
    st.sidebar.info("Using default generated dataset")
    df = generate_default_data()

# -------------------------------
# 2. FILTERS
# -------------------------------
st.sidebar.header("🎛️ Filters")

date_range = st.sidebar.date_input("Select Date Range",
                                  [df['Transaction_Date'].min(), df['Transaction_Date'].max()])

product_filter = st.sidebar.multiselect("Select Product Type",
                                        options=df['Product_Type'].unique(),
                                        default=df['Product_Type'].unique())

filtered_df = df[
    (df['Transaction_Date'] >= pd.to_datetime(date_range[0])) &
    (df['Transaction_Date'] <= pd.to_datetime(date_range[1])) &
    (df['Product_Type'].isin(product_filter))
]

# -------------------------------
# 3. KPI METRICS
# -------------------------------
st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", len(filtered_df))
col2.metric("Total Amount", f"₹ {filtered_df['Amount'].sum():,.0f}")
col3.metric("Total Profit", f"₹ {filtered_df['Profit'].sum():,.0f}")
col4.metric("Avg Risk Score", round(filtered_df['Risk_Score'].mean(), 2))

# -------------------------------
# 4. TABS
# -------------------------------
tab1, tab2, tab3, tab4 = st.tabs(["📊 Overview", "📈 Trends", "⚠️ Risk Analysis", "💡 Insights"])

# -------------------------------
# TAB 1: OVERVIEW
# -------------------------------
with tab1:
    st.subheader("Product Comparison")

    fig, ax = plt.subplots()
    sns.barplot(data=filtered_df, x='Product_Type', y='Amount', estimator=sum, palette='viridis', ax=ax)
    ax.set_title("Total Volume by Product Type")
    st.pyplot(fig)

    st.dataframe(filtered_df)

# -------------------------------
# TAB 2: TRENDS
# -------------------------------
with tab2:
    st.subheader("Transaction Trends Over Time")

    trend_df = filtered_df.groupby('Transaction_Date').agg({'Amount': 'sum'}).reset_index()

    fig, ax = plt.subplots()
    ax.plot(trend_df['Transaction_Date'], trend_df['Amount'])
    ax.set_title("Daily Transaction Trend")
    st.pyplot(fig)

# -------------------------------
# TAB 3: RISK ANALYSIS
# -------------------------------
with tab3:
    st.subheader("Risk vs Profit Analysis")

    fig, ax = plt.subplots()
    sns.scatterplot(data=filtered_df, x='Risk_Score', y='Profit', hue='Product_Type', ax=ax)
    ax.set_title("Risk vs Profit Distribution")
    st.pyplot(fig)

# -------------------------------
# TAB 4: INSIGHTS
# -------------------------------
with tab4:
    st.subheader("Key Insights")

    summary = filtered_df.groupby('Product_Type').agg({
        'Amount': 'sum',
        'Profit': 'sum',
        'Risk_Score': 'mean'
    })

    st.dataframe(summary)

    st.markdown("### 📌 Insights:")

    if 'Loan' in summary.index:
        st.write(f"✔ Loans generate higher profit: ₹ {summary.loc['Loan','Profit']:.0f}")

    if 'Savings' in summary.index:
        st.write(f"✔ Savings have lower risk: {summary.loc['Savings','Risk_Score']:.2f}")

    st.write("✔ Loans are high-risk, high-return products")
    st.write("✔ Savings are stable but low-return products")