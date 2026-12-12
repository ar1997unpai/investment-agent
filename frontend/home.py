import streamlit as st
import os
from dotenv import load_dotenv
# # st.set_page_config(page_title="Agentic RAG System", layout="wide")

# # st.title(" Agentic RAG System")
# # st.caption("An AI-powered document intelligence platform")

# #st.set_page_config(page_title="Search Assist",layout="wide")
# # ---------------------------
# # LOGIN CONFIG
# # ---------------------------
load_dotenv()
USERNAME = os.getenv("APP_USERNAME") or st.secrets["APP_USERNAME"]
PASSWORD = os.getenv("APP_PASSWORD") or st.secrets["APP_PASSWORD"]

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


def login():
    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == USERNAME and password == PASSWORD:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid username or password")


# ---------------------------
# LOGIN CHECK
# ---------------------------

if not st.session_state.logged_in:
    login()
    st.stop()



#------------------------------------
# Dashboard starts here
#-------------------------------------

col_title, col_logout = st.columns([10,1])

with col_title:
    st.title("🚀 Investments")
    st.caption("Your investment partner")
    # st.write("---")
    st.divider()

    col1, col2 = st.columns(2, gap="large")

    # -------- Upload Section --------
    with col1:
        st.markdown("## 📄 Add Transactions")
        st.write(
            """
            Add all your transaction here.
            """
        )

        # st.container(height=20)

        if st.button("Add my transactions", use_container_width=True):
            st.switch_page("pages/addTrans.py")

    # -------- Chat Section --------
    with col2:
        st.markdown("## 📄 Show all transactions")
        st.write(
            """
            Show all transactions  
            """
        )

        # st.container(height=20)

        if st.button("Show my transactions", use_container_width=True):
            st.switch_page("pages/showTrans.py")

    st.divider()

    st.info("System Status: 🟢 Ready")
with col_logout:
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()




