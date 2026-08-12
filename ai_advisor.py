from expense_manager import load_expenses


# ------------------------------------
# AI Spending Advisor
# ------------------------------------
def get_ai_advice():

    df = load_expenses()

    if df.empty:
        return [
            "No expenses found. Start adding expenses."
        ]

    total = df["Amount"].sum()

    category_total = (
        df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    advice = []

    highest_category = category_total.idxmax()
    highest_amount = category_total.max()

    highest_percentage = (highest_amount / total) * 100

    advice.append(
        f"📊 Highest spending: {highest_category} (₹{highest_amount:.2f})"
    )

    # ------------------------
    # Food
    # ------------------------
    if "Food" in category_total.index:

        food_percent = (category_total["Food"] / total) * 100

        if food_percent > 40:
            advice.append(
                "🍔 Food expenses are above 40%. Consider cooking at home more often."
            )

    # ------------------------
    # Shopping
    # ------------------------
    if "Shopping" in category_total.index:

        shopping_percent = (category_total["Shopping"] / total) * 100

        if shopping_percent > 30:
            advice.append(
                "🛍 Shopping expenses are high. Try limiting unnecessary purchases."
            )

    # ------------------------
    # Travel
    # ------------------------
    if "Travel" in category_total.index:

        travel_percent = (category_total["Travel"] / total) * 100

        if travel_percent > 25:
            advice.append(
                "🚗 Travel expenses are high. Consider public transport or carpooling."
            )

    # ------------------------
    # Entertainment
    # ------------------------
    if "Entertainment" in category_total.index:

        entertainment_percent = (
            category_total["Entertainment"] / total
        ) * 100

        if entertainment_percent > 20:
            advice.append(
                "🎬 Entertainment spending is increasing. Set a monthly limit."
            )

    # ------------------------
    # Education
    # ------------------------
    if "Education" in category_total.index:

        advice.append(
            "📚 Great! Investing in education is always valuable."
        )

    # ------------------------
    # Overall Advice
    # ------------------------
    if highest_percentage < 30:

        advice.append(
            "✅ Excellent! Your spending is well balanced."
        )

    if total > 50000:

        advice.append(
            "⚠ Your total expenses are quite high this month."
        )

    if total < 10000:

        advice.append(
            "🎉 Great job! Your expenses are under control."
        )

    return advice


# ------------------------------------
# Financial Health Score
# ------------------------------------
def health_score():

    df = load_expenses()

    if df.empty:
        return 100

    total = df["Amount"].sum()

    if total <= 10000:
        return 95

    elif total <= 25000:
        return 85

    elif total <= 40000:
        return 70

    else:
        return 50
    