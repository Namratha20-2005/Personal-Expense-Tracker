import pandas as pd
import os

FILE_NAME = "expenses.csv"


# -------------------------------
# Create CSV if it doesn't exist
# -------------------------------
def initialize_file():

    if (not os.path.exists(FILE_NAME)) or os.path.getsize(FILE_NAME) == 0:

        df = pd.DataFrame(columns=[
            "Date",
            "Expense",
            "Category",
            "Amount"
        ])

        df.to_csv(FILE_NAME, index=False)


# -------------------------------
# Load Expenses
# -------------------------------
def load_expenses():

    initialize_file()

    try:
        return pd.read_csv(FILE_NAME)

    except pd.errors.EmptyDataError:

        initialize_file()

        return pd.read_csv(FILE_NAME)


# -------------------------------
# Add Expense
# -------------------------------
def add_expense(date, expense, category, amount):

    df = load_expenses()

    new_row = pd.DataFrame({
        "Date": [date],
        "Expense": [expense],
        "Category": [category],
        "Amount": [float(amount)]
    })

    df = pd.concat([df, new_row], ignore_index=True)

    df.to_csv(FILE_NAME, index=False)


# -------------------------------
# Delete Expense
# -------------------------------
def delete_expense(index):

    df = load_expenses()

    if 0 <= index < len(df):

        df = df.drop(index)

        df.reset_index(drop=True, inplace=True)

        df.to_csv(FILE_NAME, index=False)


# -------------------------------
# Edit Expense
# -------------------------------
def edit_expense(index, date, expense, category, amount):

    df = load_expenses()

    if 0 <= index < len(df):

        df.loc[index] = [
            date,
            expense,
            category,
            float(amount)
        ]

        df.to_csv(FILE_NAME, index=False)


# -------------------------------
# Total Expense
# -------------------------------
def get_total_expense():

    df = load_expenses()

    if df.empty:
        return 0

    return float(df["Amount"].sum())


# -------------------------------
# Category Total
# -------------------------------
def category_total():

    df = load_expenses()

    if df.empty:
        return pd.Series(dtype=float)

    return df.groupby("Category")["Amount"].sum()


# -------------------------------
# Monthly Summary
# -------------------------------
def monthly_summary():

    df = load_expenses()

    if df.empty:
        return pd.Series(dtype=float)

    df["Date"] = pd.to_datetime(df["Date"])

    df["Month"] = df["Date"].dt.strftime("%B %Y")

    return df.groupby("Month")["Amount"].sum()