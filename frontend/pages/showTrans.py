import os
import streamlit as st
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")

st.set_page_config(page_title="Investment Returns", layout="wide")

# -------- API CONFIG --------
API_URL = f"{API_BASE_URL}/transaction/showAll"

# -------- HEADER --------
st.title("📈 Investment Returns")
st.caption("Backend connected to MongoDB")
st.divider()


# -------- FETCH DATA --------
@st.cache_data(ttl=60)
def fetch_transactions():
    try:
        response = requests.get(API_URL, timeout=30)
        response.raise_for_status()
        data = response.json()

        if not isinstance(data, list):
            raise ValueError("Invalid API response")

        return data

    except requests.exceptions.Timeout:
        st.error("Backend took too long to respond. Check that the backend is running and try again.")
        return None

    except requests.exceptions.ConnectionError:
        st.error("Unable to connect to backend API.")
        return None

    except Exception as e:
        st.error(f"Unexpected error: {e}")
        return None


# -------- LAYOUT --------
table_col, button_col = st.columns([3, 1], gap="medium")


with table_col:

    st.header("All Withdrawal Transactions")

    with st.spinner("Loading transactions..."):
        data = fetch_transactions()

    if not data:
        st.stop()

    # -------- DATAFRAME --------
    df = pd.DataFrame(data)

    # Clean date
    df["date"] = pd.to_datetime(df["date"]).dt.date

    # Serial number
    df.insert(0, "Sl No", range(1, len(df) + 1))

    # Total withdrawal all time
    total_all_time = df["Amount"].sum()

    st.subheader("All Transactions")
    st.dataframe(df, hide_index=True, use_container_width=True)

    # -------- ANALYTICS --------

    df["date"] = pd.to_datetime(df["date"])
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.strftime("%b")
    df["month_num"] = df["date"].dt.month

    # Year filter
    years = sorted(df["year"].unique())
    selected_year = st.selectbox("Select Year", years)

    filtered_df = df[df["year"] == selected_year]

    # -------- METRICS --------
    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Withdrawals (All Time)",
            f"₹ {total_all_time:,}"
        )

    with col2:
        st.metric(
            f"Total Withdrawals ({selected_year})",
            f"₹ {filtered_df['Amount'].sum():,}"
        )

    # -------- MONTHLY CHART --------
    monthly = (
        filtered_df
        .groupby(["month", "month_num"])["Amount"]
        .sum()
        .reset_index()
        .sort_values("month_num")
    )

    st.subheader("Monthly Withdrawals")

    st.bar_chart(
        monthly.set_index("month")["Amount"],
        use_container_width=True
    )


# -------- SIDE BUTTONS --------
with button_col:

    st.write("")
    st.write("")
    st.write("")

    if st.button("🔄 Refresh Data"):
        st.cache_data.clear()
        st.rerun()

    if st.button("🏠 Home"):
        st.switch_page("home.py")