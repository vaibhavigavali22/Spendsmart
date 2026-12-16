
from flask import Flask, render_template, request, redirect, url_for, flash
from db import get_connection

app = Flask(__name__)
app.secret_key = "spendsmart_secret_key"


# ----------------------------------
# 1. Dashboard
# ----------------------------------

@app.route("/")
def home():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    # Calculate total expenses
    cursor.execute("""
        SELECT SUM(amount) AS total
        FROM expenses
    """)
    total_expenses = float(cursor.fetchone()["total"] or 0)

    # Calculate current month's expenses
    cursor.execute("""
        SELECT SUM(amount) AS total
        FROM expenses
        WHERE MONTH(expense_date) = MONTH(CURDATE())
        AND YEAR(expense_date) = YEAR(CURDATE())
    """)
    monthly_expenses = float(cursor.fetchone()["total"] or 0)

    # Count total transactions
    cursor.execute("""
        SELECT COUNT(*) AS total
        FROM expenses
    """)
    expense_count = cursor.fetchone()["total"]

    # Get five recent expenses
    cursor.execute("""
        SELECT *
        FROM expenses
        ORDER BY expense_date DESC, id DESC
        LIMIT 5
    """)
    recent_expenses = cursor.fetchall()

    # Get category-wise expense totals
    cursor.execute("""
        SELECT category, SUM(amount) AS total
        FROM expenses
        GROUP BY category
    """)
    category_results = cursor.fetchall()

    categories = []
    category_amounts = []

    for item in category_results:
        categories.append(item["category"])
        category_amounts.append(float(item["total"]))

    cursor.close()
    connection.close()

    return render_template(
        "index.html",
        total_expenses=total_expenses,
        monthly_expenses=monthly_expenses,
        expense_count=expense_count,
        recent_expenses=recent_expenses,
        categories=categories,
        category_amounts=category_amounts
    )


# ----------------------------------
# 2. Add Expense
# ----------------------------------

@app.route("/add-expense", methods=["GET", "POST"])
def add_expense():

    if request.method == "POST":

        title = request.form["title"]
        amount = request.form["amount"]
        category = request.form["category"]
        expense_date = request.form["expense_date"]
        description = request.form["description"]

        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO expenses
            (title, amount, category, expense_date, description)
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            title,
            amount,
            category,
            expense_date,
            description
        )

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        flash("Expense added successfully!", "success")

        return redirect(url_for("home"))

    return render_template("add_expense.html")


# ----------------------------------
# 3. View All Transactions
# ----------------------------------

@app.route("/transactions")
def transactions():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM expenses
        ORDER BY expense_date DESC, id DESC
    """)

    all_expenses = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "transactions.html",
        expenses=all_expenses
    )


# ----------------------------------
# 4. Edit Expense
# ----------------------------------

@app.route("/edit-expense/<int:id>", methods=["GET", "POST"])
def edit_expense(id):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == "POST":

        title = request.form["title"]
        amount = request.form["amount"]
        category = request.form["category"]
        expense_date = request.form["expense_date"]
        description = request.form["description"]

        query = """
            UPDATE expenses
            SET title = %s,
                amount = %s,
                category = %s,
                expense_date = %s,
                description = %s
            WHERE id = %s
        """

        values = (
            title,
            amount,
            category,
            expense_date,
            description,
            id
        )

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        flash("Expense updated successfully!", "success")

        return redirect(url_for("transactions"))

    cursor.execute(
        "SELECT * FROM expenses WHERE id = %s",
        (id,)
    )

    expense = cursor.fetchone()

    cursor.close()
    connection.close()

    if expense is None:
        return "Expense not found", 404

    return render_template(
        "edit_expense.html",
        expense=expense
    )


# ----------------------------------
# 5. Delete Expense
# ----------------------------------

@app.route("/delete-expense/<int:id>", methods=["POST"])
def delete_expense(id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = %s",
        (id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    flash("Expense deleted successfully!", "success")

    return redirect(url_for("transactions"))



# ----------------------------------
# 6. Monthly Expense Summary
# ----------------------------------

@app.route("/monthly-summary")
def monthly_summary():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    # Get all expenses
    cursor.execute("""
        SELECT expense_date, amount
        FROM expenses
        ORDER BY expense_date DESC
    """)

    expenses = cursor.fetchall()

    cursor.close()
    connection.close()

    # Group expenses month-wise using Python
    monthly_data = {}

    for expense in expenses:

        expense_date = expense["expense_date"]

        month_key = (
            expense_date.year,
            expense_date.month
        )

        if month_key not in monthly_data:
            monthly_data[month_key] = {
                "year": expense_date.year,
                "month_number": expense_date.month,
                "total": 0,
                "transaction_count": 0
            }

        monthly_data[month_key]["total"] += float(expense["amount"])
        monthly_data[month_key]["transaction_count"] += 1

    # Sort months from newest to oldest
    monthly_data = sorted(
        monthly_data.values(),
        key=lambda item: (item["year"], item["month_number"]),
        reverse=True
    )

    return render_template(
        "monthly_summary.html",
        monthly_data=monthly_data
    )


# ----------------------------------
# Run Flask Application
# ----------------------------------

if __name__ == "__main__":
    app.run(debug=True)
