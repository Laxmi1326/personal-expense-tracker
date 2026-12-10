import plotly.express as px

from analytics import (
    calculate_summary,
    category_expenses,
    monthly_expenses
)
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


# Financial Dashboard
st.divider()
st.header("Financial Dashboard")

if not df.empty:

    income, expenses, balance = calculate_summary(df)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Income", f"₹{income:,.2f}")

    col2.metric("Total Expenses", f"₹{expenses:,.2f}")

    col3.metric("Remaining Balance", f"₹{balance:,.2f}")

    # Category-wise expenses
    category_data = category_expenses(df)

    if not category_data.empty:

        st.subheader("Expense Analysis")

        col4, col5 = st.columns(2)

        # Pie chart
        pie_chart = px.pie(
            category_data,
            names="Category",
            values="Amount",
            title="Expense Distribution",
            hole=0.4
        )

        col4.plotly_chart(pie_chart)

        # Bar chart
        bar_chart = px.bar(
            category_data,
            x="Category",
            y="Amount",
            color="Category",
            title="Category-wise Expenses"
        )

        col5.plotly_chart(bar_chart)

        # Monthly expense chart
        monthly_data = monthly_expenses(df)

        monthly_chart = px.line(
            monthly_data,
            x="Month",
            y="Amount",
            markers=True,
            title="Monthly Spending Trend"
        )

        st.plotly_chart(monthly_chart)

    else:
        st.info("Add expenses to view charts.")

else:
    st.info("Add transactions to view your dashboard.")
