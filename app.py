import os
import json
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

file_path = os.path.join(os.path.dirname(__file__), "expenses.json")

if not os.path.exists(file_path):
    with open(file_path, "w") as f:
        json.dump([], f)


def load_expenses():
    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except:
        return []


def save_expenses(data):
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)


@app.route("/", methods=["GET", "POST"])
def home():
    expenses = load_expenses()

    if request.method == "POST":
        action = request.form.get("action")

        if action == "add":
            try:
                amount = float(request.form.get("amount"))
            except:
                amount = 0

            category = request.form.get("category", "").strip().lower()

            if amount > 0 and category:
                expenses.append({"amount": amount, "category": category})
                save_expenses(expenses)

        elif action == "delete":
            try:
                index = int(request.form.get("index"))
                if 0 <= index < len(expenses):
                    expenses.pop(index)
                    save_expenses(expenses)
            except:
                pass

        return redirect("/#add-expense")

    total = sum(e["amount"] for e in expenses)

    category_totals = {}
    for e in expenses:
        cat = e["category"]
        category_totals[cat] = category_totals.get(cat, 0) + e["amount"]

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        category_totals=category_totals
    )


if __name__ == "__main__":
    app.run(debug=True)