import os
import streamlit as st
import requests
from datetime import date
from dotenv import load_dotenv

load_dotenv()
API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")

st.title("Add Transactions.")
st.write("These are the amounts receieved from the investments. ")
st.divider()
col1, col2 = st.columns([8,2])
with col2:
    if st.button("🏠 Home"):
        st.switch_page("home.py")

with col1:
    st.write("Add the transaction amount in INR only.")
    # uploaded_file = st.file_uploader("Upload your docuent", type=["pdf","txt"])
    # if uploaded_file is not None:
    #     st.write("Selected file(s): ", uploaded_file.name)
    #     st.write("Uploaded file size(s): ", uploaded_file.size, "bytes")
    #     if st.button("Upload File",use_container_width=True):
    #         files = {
    #             "file": (uploaded_file.name,uploaded_file.getvalue(),uploaded_file.type)
    #         }

    #         with st.spinner("Uploading and Processing..."):
    #             try:
    #                 response = requests.post(
    #                     "http://127.0.0.1:8000/upload",
    #                     files=files,
    #                     timeout=120
    #                 )
    #                 if response.status_code == 200:
    #                     st.success(response.json()["message"])
    #                 else:
    #                     st.error(response.text)
    #             except Exception as e:
    #                 st.error(str(e))
    with st.form("transaction_form"):
        amount = st.number_input("Amount", min_value=0.0,step=100.0)
        txn_date = st.date_input("Date",value=date.today())
        submitted = st.form_submit_button("Submit")
    if submitted:
        payload = {
            "Amount": float(amount),
            "date": str(txn_date)  # converts to "YYYY-MM-DD"
        }

        try:
            response = requests.post(
                f"{API_BASE_URL}/transaction/add",
                json=payload
            )

            if response.status_code == 200:
                st.success(f"Transaction added successfully! ID: {response.json()}")
            else:
                st.error(f"Failed: {response.status_code} - {response.text}")

        except Exception as e:
            st.error(f"Could not connect to API: {e}")