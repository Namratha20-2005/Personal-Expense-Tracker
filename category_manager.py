import os

CATEGORY_FILE = "categories.txt"

# Default Categories
DEFAULT_CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Education",
    "Entertainment",
    "Medical",
    "Bills",
    "Other"
]


# -------------------------------
# Create category file
# -------------------------------
def initialize_categories():

    if not os.path.exists(CATEGORY_FILE):

        with open(CATEGORY_FILE, "w") as file:

            for category in DEFAULT_CATEGORIES:
                file.write(category + "\n")


# -------------------------------
# Load Categories
# -------------------------------
def load_categories():

    initialize_categories()

    with open(CATEGORY_FILE, "r") as file:

        categories = [line.strip() for line in file.readlines()]

    return categories


# -------------------------------
# Add Category
# -------------------------------
def add_category(category):

    category = category.strip()

    if category == "":
        return

    categories = load_categories()

    if category not in categories:

        categories.append(category)

        with open(CATEGORY_FILE, "w") as file:

            for item in categories:
                file.write(item + "\n")


# -------------------------------
# Delete Category
# -------------------------------
def delete_category(category):

    categories = load_categories()

    if category in DEFAULT_CATEGORIES:
        return

    if category in categories:

        categories.remove(category)

        with open(CATEGORY_FILE, "w") as file:

            for item in categories:
                file.write(item + "\n")