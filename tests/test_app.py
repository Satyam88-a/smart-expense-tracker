import pytest

from app import create_app
from app.db import get_db, init_db


@pytest.fixture
def app(tmp_path):
    database_path = tmp_path / "test_expenses.db"

    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-secret-key",
        "DATABASE": str(database_path),
    })

    with app.app_context():
        init_db()

    yield app


@pytest.fixture
def client(app):
    return app.test_client()


def test_dashboard_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Dashboard" in response.data


def test_transactions_page_loads(client):
    response = client.get("/transactions")
    assert response.status_code == 200


def test_add_expense(client, app):
    response = client.post(
        "/transactions",
        data={
            "title": "Test Grocery",
            "amount": "500",
            "type": "expense",
            "category": "Food",
            "date": "2026-11-29",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Test Grocery" in response.data

    with app.app_context():
        db = get_db()
        transaction = db.execute(
            "SELECT * FROM transactions WHERE title = ?",
            ("Test Grocery",),
        ).fetchone()

        assert transaction is not None
        assert transaction["amount"] == 500


def test_add_income(client):
    response = client.post(
        "/transactions",
        data={
            "title": "Monthly Salary",
            "amount": "25000",
            "type": "income",
            "category": "Salary",
            "date": "2026-11-29",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Monthly Salary" in response.data


def test_reports_page_loads(client):
    response = client.get("/reports")
    assert response.status_code == 200


def test_invalid_page_returns_404(client):
    response = client.get("/this-page-does-not-exist")
    assert response.status_code == 404
