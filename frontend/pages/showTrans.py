import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Chat", layout="wide")

# -------- Header --------
st.title("Investment Returns!")
#st.caption("Ask questions from your uploaded documents")

st.divider()


# -------- Layout Columns --------
allTrans_col, button_col = st.columns([3, 1], gap="medium")

# -------- Chat Column --------
with allTrans_col:
    st.title("All Withdrawal Transactions")
    try:
        # Fetch data from FastAPI
        url = "https://investment-agent.onrender.com/transaction/showAll"
        data = requests.get(url).json()

        # Convert to DataFrame
        df = pd.DataFrame(data)

        # Convert date column
        df["date"] = pd.to_datetime(df["date"])

        # Remove time
        df["date"] = df["date"].dt.date

        # Add Serial Number starting from 1
        df.insert(0, "Sl No", range(1, len(df) + 1))
        all_transaction_amount = df["Amount"].sum()
        # Show Table
        st.subheader("All Transactions")
        st.dataframe(df, hide_index=True)

        # Prepare data for charts
        df["date"] = pd.to_datetime(df["date"])
        df["year"] = df["date"].dt.year
        df["month"] = df["date"].dt.strftime("%b")
        df["month_num"] = df["date"].dt.month

        # Year Filter
        years = sorted(df["year"].unique())
        selected_year = st.selectbox("Select Year", years)
        with st.spinner("Updating dashboard..."):
            filtered_df = df[df["year"] == selected_year]

        # Total Withdrawal Metric
        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Withdrawals (All Time)",
                f"₹ {all_transaction_amount:,}"
            )

        with col2:
            st.metric(
                f"Total Withdrawals ({selected_year})",
                f"₹ {filtered_df['Amount'].sum():,}"
            )

        # Month wise aggregation
        #monthly = (
        #     filtered_df
        #     .groupby(["month", "month_num"])["Amount"]
        #     .sum()
        #     .reset_index()
        #     .sort_values("month_num")
        # )
        # monthly = monthly.sort_values("month_num")

        # # Bar Chart
        # st.subheader("Monthly Withdrawals")
        # st.bar_chart(
        #     monthly.set_index("month")["Amount"]
        # )

    except Exception as e:
        st.error(f"Could not connect to API: {e}")
    
with button_col:
    if st.button("🧹 Refresh Page"):
        st.rerun()

    if st.button("🏠 Home"):
        st.switch_page("home.py")
