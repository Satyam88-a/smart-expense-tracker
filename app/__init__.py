import logging
import os
from logging.handlers import RotatingFileHandler
from pathlib import Path

from flask import Flask, render_template
from werkzeug.exceptions import HTTPException

from .db import init_db


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)

    app.config.from_mapping(
        SECRET_KEY=os.environ.get(
            "SECRET_KEY", "dev-only-change-me"
        ),
        DATABASE=os.environ.get(
            "DATABASE_PATH",
            str(Path(app.instance_path) / "expenses.sqlite")
        )
    )

    if test_config:
        app.config.update(test_config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    Path(app.config["DATABASE"]).parent.mkdir(
        parents=True, exist_ok=True
    )

    log_dir = Path(app.instance_path) / "logs"
    log_dir.mkdir(exist_ok=True)

    handler = RotatingFileHandler(
        log_dir / "app.log",
        maxBytes=1000000,
        backupCount=3
    )

    handler.setFormatter(logging.Formatter(
        "%(asctime)s %(levelname)s %(message)s"
    ))

    app.logger.addHandler(handler)

    init_db(app)

    from .routes import bp
    app.register_blueprint(bp)

    @app.errorhandler(HTTPException)
    def http_error(error):
        return render_template(
            "error.html",
            code=error.code,
            message=error.description
        ), error.code

    @app.errorhandler(Exception)
    def unexpected_error(error):
        app.logger.exception("Application error")
        return render_template(
            "error.html",
            code=500,
            message="Something went wrong. Please try again."
        ), 500

    return app
