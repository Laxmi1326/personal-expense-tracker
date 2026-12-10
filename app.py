
import streamlit as st
import pandas as pd
from database import create_table, add_transaction, view_transactions

# Page configuration
st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# Initialize database
create_table()

# Application title
st.title("💰 Personal Expense Tracker")
st.write("Track your income and expenses easily.")

# Transaction input
st.subheader("Add Transaction")

date = st.date_input("Select Date")

transaction_type = st.selectbox(
    "Transaction Type",
    ["Income", "Expense"]
)

if transaction_type == "Income":
    categories = ["Salary", "Freelancing", "Other"]
else:
    categories = [
        "Food", "Travel", "Shopping",
        "Education", "Bills", "Health", "Other"
    ]

category = st.selectbox("Category", categories)

amount = st.number_input(
    "Amount (₹)",
    min_value=0.0,
    step=10.0
)

description = st.text_input("Description")

# Save transaction
if st.button("Add Transaction"):
    if amount > 0:
        add_transaction(
            str(date),
            transaction_type,
            category,
            amount,
            description
        )
        st.success("Transaction added successfully!")
    else:
        st.error("Please enter a valid amount.")

# Display transactions
st.subheader("Transaction History")

data = view_transactions()

df = pd.DataFrame(
    data,
    columns=[
        "ID", "Date", "Type",
        "Category", "Amount", "Description"
    ]
)

if not df.empty:
    st.dataframe(df, use_container_width=True)
else:
    st.info("No transactions found.")
