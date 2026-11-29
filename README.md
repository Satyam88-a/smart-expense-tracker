# Smart Expense Tracker

A simple, mobile-friendly expense tracking web application built with Python, Flask, SQLite, HTML, CSS, Bootstrap, and JavaScript.

## Features

- Add income and expense transactions
- Categorize transactions
- View total income, expenses, and balance
- View recent transactions
- Delete transactions
- Monthly income and expense reports
- Expense category charts
- Responsive design for mobile and desktop
- SQLite database storage

## Project Structure

```text
smart-expense-tracker/
├── app/
│   ├── __init__.py
│   ├── db.py
│   ├── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── transactions.html
│   │   ├── reports.html
│   │   └── error.html
│   └── static/
│       ├── style.css
│       └── app.js
├── tests/
│   └── test_app.py
├── run.py
├── requirements.txt
├── README.md
├── Procfile
├── render.yaml
├── .gitignore
└── .env.example
```

## Requirements

- Python 3.10 or later
- pip

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/smart-expense-tracker.git
cd smart-expense-tracker
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows:

```bash
venv\Scripts\activate
```

macOS / Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python run.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Run Tests

```bash
pytest
```

## Deployment on Render

1. Push the project to GitHub.
2. Create a new Web Service on Render.
3. Connect your GitHub repository.
4. Set the Build Command:

```bash
pip install -r requirements.txt
```

5. Set the Start Command:

```bash
gunicorn run:app
```

6. Add an environment variable named `SECRET_KEY` with a strong random value.
7. Deploy the application.

## Database

The application uses SQLite for local development.

For production deployments, configure persistent storage or a PostgreSQL database to protect user data from being lost during redeployments or restarts.

## Author

Created as a Python Capstone Project.

## License

This project is available for educational and personal use.
