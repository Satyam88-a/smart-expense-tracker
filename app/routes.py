from datetime import date

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for
)

from .db import get_db

bp = Blueprint("main", __name__)

CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Health",
    "Education",
    "Salary",
    "Freelance",
    "Other"
]


@bp.get("/")
def dashboard():
    db = get_db()

    summary = db.execute("""
        SELECT
        COALESCE(SUM(
            CASE WHEN kind='income'
            THEN amount ELSE 0 END
        ), 0) AS income,

        COALESCE(SUM(
            CASE WHEN kind='expense'
            THEN amount ELSE 0 END
        ), 0) AS expense

        FROM transactions
    """).fetchone()

    recent = db.execute("""
        SELECT * FROM transactions
        ORDER BY txn_date DESC, id DESC
        LIMIT 8
    """).fetchall()

    monthly = db.execute("""
        SELECT
        substr(txn_date, 1, 7) AS month,

        SUM(CASE WHEN kind='income'
        THEN amount ELSE 0 END) AS income,

        SUM(CASE WHEN kind='expense'
        THEN amount ELSE 0 END) AS expense

        FROM transactions
        GROUP BY month
        ORDER BY month DESC
        LIMIT 6
    """).fetchall()

    categories = db.execute("""
        SELECT category, SUM(amount) AS total
        FROM transactions
        WHERE kind='expense'
        GROUP BY category
        ORDER BY total DESC
    """).fetchall()

    return render_template(
        "dashboard.html",
        summary=summary,
        recent=recent,
        monthly=list(reversed(monthly)),
        categories=categories
    )


@bp.route("/transactions", methods=["GET", "POST"])
def transactions():
    db = get_db()

    if request.method == "POST":

        kind = request.form.get("kind", "")
        title = request.form.get("title", "").strip()
        category = request.form.get("category", "")
        txn_date = request.form.get("txn_date", "")
        notes = request.form.get("notes", "").strip()
        raw_amount = request.form.get("amount", "")

        try:
            amount = float(raw_amount)

            if amount <= 0:
                raise ValueError

        except (TypeError, ValueError):
            flash(
                "Please enter an amount greater than zero.",
                "danger"
            )
            return redirect(url_for("main.transactions"))

        try:
            date.fromisoformat(txn_date)

        except ValueError:
            flash("Please select a valid date.", "danger")
            return redirect(url_for("main.transactions"))

        if (
            kind not in ("income", "expense")
            or not title
            or len(title) > 100
            or category not in CATEGORIES
        ):
            flash(
                "Please provide valid transaction details.",
                "danger"
            )
            return redirect(url_for("main.transactions"))

        try:
            db.execute("""
                INSERT INTO transactions
                (kind, title, amount, category, txn_date, notes)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                kind,
                title,
                amount,
                category,
                txn_date,
                notes
            ))

            db.commit()

            current_app.logger.info(
                "Created transaction: %s", title
            )

            flash(
                "Transaction added successfully.",
                "success"
            )

        except Exception:
            db.rollback()

            current_app.logger.exception(
                "Could not save transaction"
            )

            flash("Unable to save transaction.", "danger")

        return redirect(url_for("main.transactions"))

    rows = db.execute("""
        SELECT * FROM transactions
        ORDER BY txn_date DESC, id DESC
    """).fetchall()

    return render_template(
        "transactions.html",
        transactions=rows,
        categories=CATEGORIES,
        today=date.today().isoformat()
    )


@bp.post("/transactions/<int:transaction_id>/delete")
def delete_transaction(transaction_id):

    db = get_db()

    cursor = db.execute(
        "DELETE FROM transactions WHERE id=?",
        (transaction_id,)
    )

    db.commit()

    if cursor.rowcount:
        flash("Transaction deleted.", "success")
    else:
        flash("Transaction not found.", "warning")

    return redirect(url_for("main.transactions"))


@bp.get("/reports")
def reports():

    db = get_db()

    categories = db.execute("""
        SELECT category, SUM(amount) AS total
        FROM transactions
        WHERE kind='expense'
        GROUP BY category
        ORDER BY total DESC
    """).fetchall()

    monthly = db.execute("""
        SELECT
        substr(txn_date, 1, 7) AS month,

        SUM(CASE WHEN kind='income'
        THEN amount ELSE 0 END) AS income,

        SUM(CASE WHEN kind='expense'
        THEN amount ELSE 0 END) AS expense

        FROM transactions
        GROUP BY month
        ORDER BY month
    """).fetchall()

    return render_template(
        "reports.html",
        categories=categories,
        monthly=monthly
    )
