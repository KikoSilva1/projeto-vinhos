"""Health check endpoint for Railway and load balancers."""
from flask import Blueprint, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.route("", methods=["GET"])
@health_bp.route("/", methods=["GET"])
def get_health():
    """Return service health status."""
    return jsonify({"status": "ok"})
