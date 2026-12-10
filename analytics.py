
import pandas as pd


# Calculate income, expenses and balance
def calculate_summary(df):

    income = df[df["Type"] == "Income"]["Amount"].sum()

    expenses = df[df["Type"] == "Expense"]["Amount"].sum()

    balance = income - expenses

    return income, expenses, balance


# Calculate category-wise expenses
def category_expenses(df):

    expense_df = df[df["Type"] == "Expense"]

    result = expense_df.groupby("Category")["Amount"].sum()

    return result.reset_index()


# Calculate monthly expenses
def monthly_expenses(df):

    expense_df = df[df["Type"] == "Expense"].copy()

    expense_df["Date"] = pd.to_datetime(expense_df["Date"])

    expense_df["Month"] = expense_df["Date"].dt.strftime("%Y-%m")

    result = expense_df.groupby("Month")["Amount"].sum()

    return result.reset_index()
