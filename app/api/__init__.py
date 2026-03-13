"""API blueprints registration."""
from flask import Blueprint

from app.api.wines import wines_bp
from app.api.health import health_bp


def register_blueprints(app):
    """Register all API blueprints under /api/v1."""
    api_v1 = Blueprint("api_v1", __name__, url_prefix="/api/v1")
    api_v1.register_blueprint(health_bp, url_prefix="/health")
    api_v1.register_blueprint(wines_bp, url_prefix="/wines")
    app.register_blueprint(api_v1)
