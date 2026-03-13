"""Wines API."""
from flask import Blueprint, jsonify, request

from app.extensions import db
from app.models import Wine

wines_bp = Blueprint("wines", __name__)


@wines_bp.route("", methods=["GET"])
def list_wines():
    """List wines with optional pagination and filters."""
    page = request.args.get("page", 1, type=int)
    per_page = min(request.args.get("per_page", 20, type=int), 100)
    country = request.args.get("country", type=str)
    variety = request.args.get("variety", type=str)

    q = Wine.query
    if country:
        q = q.filter(Wine.country == country)
    if variety:
        q = q.filter(Wine.variety == variety)
    pagination = q.order_by(Wine.name).paginate(page=page, per_page=per_page)

    return jsonify(
        {
            "items": [w.to_dict() for w in pagination.items],
            "total": pagination.total,
            "page": page,
            "per_page": per_page,
            "pages": pagination.pages,
        }
    )


@wines_bp.route("/<int:wine_id>", methods=["GET"])
def get_wine(wine_id):
    """Get a single wine by id."""
    wine = Wine.query.get_or_404(wine_id)
    return jsonify(wine.to_dict())


@wines_bp.route("", methods=["POST"])
def create_wine():
    """Create a new wine (admin use)."""
    data = request.get_json() or {}
    wine = Wine(
        name=data.get("name", "").strip() or None,
        producer=data.get("producer"),
        region=data.get("region"),
        country=data.get("country"),
        variety=data.get("variety"),
        year=data.get("year"),
        price_cents=data.get("price_cents"),
        stock=data.get("stock", 0),
        description=data.get("description"),
        image_url=data.get("image_url"),
    )
    if not wine.name:
        return jsonify({"error": "name is required"}), 400
    db.session.add(wine)
    db.session.commit()
    return jsonify(wine.to_dict()), 201


@wines_bp.route("/<int:wine_id>", methods=["PATCH"])
def update_wine(wine_id):
    """Update a wine (admin use)."""
    wine = Wine.query.get_or_404(wine_id)
    data = request.get_json() or {}
    for key in ("name", "producer", "region", "country", "variety", "year",
                "price_cents", "stock", "description", "image_url"):
        if key in data:
            setattr(wine, key, data[key])
    db.session.commit()
    return jsonify(wine.to_dict())


@wines_bp.route("/<int:wine_id>", methods=["DELETE"])
def delete_wine(wine_id):
    """Delete a wine (admin use)."""
    wine = Wine.query.get_or_404(wine_id)
    db.session.delete(wine)
    db.session.commit()
    return "", 204
