import numpy as np
from expense_manager import load_expenses


# -----------------------------
# Total Expense
# -----------------------------
def get_total_expense():

    df = load_expenses()

    if df.empty:
        return 0

    return float(df["Amount"].sum())


# -----------------------------
# Average Expense
# -----------------------------
def get_average_expense():

    df = load_expenses()

    if df.empty:
        return 0

    return float(np.mean(df["Amount"]))


# -----------------------------
# Highest Expense
# -----------------------------
def get_highest_expense():

    df = load_expenses()

    if df.empty:
        return 0

    return float(np.max(df["Amount"]))


# -----------------------------
# Lowest Expense
# -----------------------------
def get_lowest_expense():

    df = load_expenses()

    if df.empty:
        return 0

    return float(np.min(df["Amount"]))


# -----------------------------
# Total Expenses Count
# -----------------------------
def get_total_transactions():

    df = load_expenses()

    return len(df)


# -----------------------------
# Category-wise Expense
# -----------------------------
def category_expense():

    df = load_expenses()

    if df.empty:
        return {}

    return df.groupby("Category")["Amount"].sum().to_dict()


# -----------------------------
# Monthly Expense
# -----------------------------
def monthly_expense():

    df = load_expenses()

    if df.empty:
        return {}

    df["Date"] = np.array(df["Date"], dtype="datetime64")

    df["Month"] = df["Date"].dt.strftime("%B %Y")

    return df.groupby("Month")["Amount"].sum().to_dict()


# -----------------------------
# Today's Expense
# -----------------------------
def today_expense():

    df = load_expenses()

    if df.empty:
        return 0

    today = np.datetime64("today")

    df["Date"] = np.array(df["Date"], dtype="datetime64")

    today_df = df[df["Date"] == today]

    return float(today_df["Amount"].sum())