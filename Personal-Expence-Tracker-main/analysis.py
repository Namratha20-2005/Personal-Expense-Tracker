import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from expense_manager import load_expenses


# ---------------------------------
# Expense Summary
# ---------------------------------
def expense_summary():

    df = load_expenses()

    if df.empty:
        return {
            "Total Expense": 0,
            "Average Expense": 0,
            "Highest Expense": 0,
            "Lowest Expense": 0,
            "Total Transactions": 0
        }

    summary = {
        "Total Expense": float(df["Amount"].sum()),
        "Average Expense": float(np.mean(df["Amount"])),
        "Highest Expense": float(np.max(df["Amount"])),
        "Lowest Expense": float(np.min(df["Amount"])),
        "Total Transactions": len(df)
    }

    return summary


# ---------------------------------
# Category Analysis
# ---------------------------------
def category_analysis():

    df = load_expenses()

    if df.empty:
        return pd.DataFrame()

    return df.groupby("Category")["Amount"].sum().reset_index()


# ---------------------------------
# Monthly Analysis
# ---------------------------------
def monthly_analysis():

    df = load_expenses()

    if df.empty:
        return pd.DataFrame()

    df["Date"] = pd.to_datetime(df["Date"])

    df["Month"] = df["Date"].dt.strftime("%B %Y")

    return df.groupby("Month")["Amount"].sum().reset_index()


# ---------------------------------
# Highest Spending Category
# ---------------------------------
def highest_category():

    data = category_analysis()

    if data.empty:
        return "No Data"

    highest = data.loc[data["Amount"].idxmax()]

    return highest["Category"]


# ---------------------------------
# Pie Chart
# ---------------------------------
def pie_chart():

    data = category_analysis()

    if data.empty:
        return None

    fig, ax = plt.subplots(figsize=(6, 6))

    ax.pie(
        data["Amount"],
        labels=data["Category"],
        autopct="%1.1f%%",
        startangle=90
    )

    ax.set_title("Category-wise Expenses")

    return fig


# ---------------------------------
# Bar Chart
# ---------------------------------
def bar_chart():

    data = monthly_analysis()

    if data.empty:
        return None

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.bar(
        data["Month"],
        data["Amount"]
    )

    ax.set_title("Monthly Expenses")

    ax.set_xlabel("Month")

    ax.set_ylabel("Amount (₹)")

    plt.xticks(rotation=45)

    return fig