import streamlit as st
import pandas as pd
from datetime import date

# Project Modules
from expense_manager import (
    add_expense,
    load_expenses
)

from category_manager import (
    load_categories,
    add_category
)

from expense_calculation import (
    get_total_expense,
    get_average_expense,
    get_highest_expense,
    get_lowest_expense,
    get_total_transactions
)

from analysis import (
    expense_summary,
    pie_chart,
    bar_chart
)

from report_generator import generate_pdf

from ai_advisor import (
    get_ai_advice,
    health_score
)

from savings_goal import (
    save_goal,
    savings_progress
)

from dark_mode import theme_toggle


# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(

    page_title="Personal Expense Tracker",

    page_icon="💰",

    layout="wide"

)


# ==========================================
# DARK MODE
# ==========================================

theme_toggle()


# ==========================================
# TITLE
# ==========================================

st.title("💰 Personal Expense Tracker")

st.markdown("---")


# ==========================================
# DASHBOARD
# ==========================================

summary = expense_summary()

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(

        "💵 Total Expense",

        f"₹ {summary['Total Expense']:.2f}"

    )

with col2:

    st.metric(

        "📊 Average Expense",

        f"₹ {summary['Average Expense']:.2f}"

    )

with col3:

    st.metric(

        "📈 Highest Expense",

        f"₹ {summary['Highest Expense']:.2f}"

    )

with col4:

    st.metric(

        "🧾 Transactions",

        summary["Total Transactions"]

    )

st.markdown("---")


# ==========================================
# ADD EXPENSE
# ==========================================

st.header("➕ Add Expense")

categories = load_categories()

c1, c2 = st.columns(2)

with c1:

    expense_name = st.text_input(

        "Expense Name"

    )

    category = st.selectbox(

        "Category",

        categories

    )

with c2:

    amount = st.number_input(

        "Amount (₹)",

        min_value=1.0,

        step=1.0

    )

    expense_date = st.date_input(

        "Date",

        value=date.today()

    )


if st.button("✅ Add Expense"):

    if expense_name == "":

        st.warning("Please enter expense name.")

    else:

        add_expense(

            str(expense_date),

            expense_name,

            category,

            amount

        )

        st.success("Expense Added Successfully!")

        st.rerun()


st.markdown("---")


# ==========================================
# ADD CATEGORY
# ==========================================

st.header("📂 Category Management")

new_category = st.text_input(

    "Add New Category"

)

if st.button("Add Category"):

    if new_category != "":

        add_category(new_category)

        st.success("Category Added")

        st.rerun()

st.markdown("---")

# ==========================================
# EXPENSE TABLE
# ==========================================

st.header("📋 Expense History")

expenses = load_expenses()

if expenses.empty:

    st.info("No expenses added yet.")

else:

    st.dataframe(
        expenses,
        use_container_width=True,
        hide_index=True
    )

st.markdown("---")


# ==========================================
# DATA ANALYSIS
# ==========================================

st.header("📊 Expense Analysis")

summary = expense_summary()

col1, col2 = st.columns(2)

with col1:

    fig = pie_chart()

    if fig:
        st.pyplot(fig)

with col2:

    fig = bar_chart()

    if fig:
        st.pyplot(fig)

st.markdown("---")


# ==========================================
# AI SPENDING ADVISOR
# ==========================================

st.header("🤖 AI Spending Advisor")

score = health_score()

st.metric(
    "Financial Health Score",
    f"{score}/100"
)

advice = get_ai_advice()

for item in advice:

    st.success(item)

st.markdown("---")


# ==========================================
# SAVINGS GOAL
# ==========================================

st.header("🎯 Savings Goal Tracker")

goal_name = st.text_input(
    "Goal Name",
    placeholder="Example : New Laptop"
)

goal_amount = st.number_input(
    "Target Amount (₹)",
    min_value=0.0,
    step=100.0
)

if st.button("💾 Save Goal"):

    if goal_name == "":

        st.warning("Please enter goal name.")

    else:

        save_goal(
            goal_name,
            goal_amount
        )

        st.success("Goal Saved Successfully!")

goal = savings_progress()

if goal["goal"] is not None:

    st.subheader("Current Goal")

    st.write(
        f"**Goal :** {goal['goal']}"
    )

    st.write(
        f"**Target :** ₹{goal['target']:,.2f}"
    )

    st.write(
        f"**Spent :** ₹{goal['spent']:,.2f}"
    )

    st.write(
        f"**Remaining :** ₹{goal['remaining']:,.2f}"
    )

    st.progress(
        goal["progress"] / 100
    )

    st.write(
        f"Progress : {goal['progress']:.1f}%"
    )

st.markdown("---")
# ==========================================
# PDF REPORT
# ==========================================

st.header("📄 Generate Report")

if st.button("📄 Generate PDF Report"):

    pdf_path = generate_pdf()

    st.success("PDF Report Generated Successfully!")

    with open(pdf_path, "rb") as pdf_file:

        st.download_button(

            label="⬇ Download PDF Report",

            data=pdf_file,

            file_name=pdf_path.split("/")[-1],

            mime="application/pdf"

        )

st.markdown("---")


# ==========================================
# COMPLETE EXPENSE SUMMARY
# ==========================================

st.header("📈 Expense Summary")

summary = expense_summary()

summary_df = pd.DataFrame({

    "Metric": [

        "Total Expense",

        "Average Expense",

        "Highest Expense",

        "Lowest Expense",

        "Total Transactions"

    ],

    "Value": [

        f"₹{summary['Total Expense']:.2f}",

        f"₹{summary['Average Expense']:.2f}",

        f"₹{summary['Highest Expense']:.2f}",

        f"₹{summary['Lowest Expense']:.2f}",

        summary["Total Transactions"]

    ]

})

st.table(summary_df)

st.markdown("---")


# ==========================================
# RAW DATA
# ==========================================

st.header("🗂 Expense Dataset")

expenses = load_expenses()

if not expenses.empty:

    st.dataframe(

        expenses,

        use_container_width=True,

        hide_index=True

    )

else:

    st.info("No expense records available.")

st.markdown("---")


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("💰 Expense Tracker")

st.sidebar.info(

"""
Personal Expense Tracker

Developed using

✅ Python

✅ Streamlit

✅ Pandas

✅ NumPy

✅ ReportLab

Features

✔ Expense Entry

✔ Category Management

✔ Expense Analysis

✔ AI Spending Advisor

✔ Savings Goal

✔ PDF Report

✔ Dark Mode

"""
)


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown(

"""
<div style='text-align:center'>

<h4>💰 Personal Expense Tracker with Report Generator</h4>

<p>Developed using Python • Streamlit • Pandas • NumPy</p>

<p>© 2026 All Rights Reserved</p>

</div>
""",

unsafe_allow_html=True

)                                           