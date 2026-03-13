"""Flask application factory for the wine shop backend."""
import os

from flask import Flask

from app.config import config_by_name
from app.extensions import db, migrate
from app.api import register_blueprints


def create_app(config_name: str | None = None) -> Flask:
    """Create and configure the Flask application."""
    config_name = config_name or os.getenv("FLASK_ENV", "development")
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    db.init_app(app)
    migrate.init_app(app, db)

    with app.app_context():
        from app import models  # noqa: F401  -- register models for migrations

    register_blueprints(app)

    @app.route("/")
    def index():
        return {"service": "wine-shop-api", "docs": "/api/v1/"}

    return app
