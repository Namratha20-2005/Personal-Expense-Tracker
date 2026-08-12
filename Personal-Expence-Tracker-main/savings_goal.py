import os
from expense_manager import load_expenses

GOAL_FILE = "goal.txt"


# ---------------------------------------
# Save Goal
# ---------------------------------------
def save_goal(goal_name, target_amount):

    with open(GOAL_FILE, "w") as file:
        file.write(f"{goal_name}\n")
        file.write(str(target_amount))


# ---------------------------------------
# Load Goal
# ---------------------------------------
def load_goal():

    if not os.path.exists(GOAL_FILE):
        return None, 0

    with open(GOAL_FILE, "r") as file:

        lines = file.readlines()

        if len(lines) < 2:
            return None, 0

        goal_name = lines[0].strip()
        target_amount = float(lines[1].strip())

    return goal_name, target_amount


# ---------------------------------------
# Savings Progress
# ---------------------------------------
def savings_progress():

    goal_name, target = load_goal()

    if target == 0:
        return {
            "goal": None,
            "target": 0,
            "spent": 0,
            "saved": 0,
            "remaining": 0,
            "progress": 0
        }

    df = load_expenses()

    spent = 0

    if not df.empty:
        spent = float(df["Amount"].sum())

    # Saved amount (target - spent)
    saved = max(target - spent, 0)

    remaining = max(target - spent, 0)

    progress = ((target - remaining) / target) * 100

    progress = min(progress, 100)

    return {

        "goal": goal_name,

        "target": target,

        "spent": spent,

        "saved": saved,

        "remaining": remaining,

        "progress": progress

    }


# ---------------------------------------
# Goal Completed?
# ---------------------------------------
def goal_completed():

    data = savings_progress()

    return data["progress"] >= 100