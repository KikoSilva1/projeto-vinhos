"""Wine model."""
from app.extensions import db


class Wine(db.Model):
    """Wine product."""

    __tablename__ = "wines"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    producer = db.Column(db.String(200))
    region = db.Column(db.String(120))
    country = db.Column(db.String(80))
    variety = db.Column(db.String(120))  # e.g. Cabernet Sauvignon
    year = db.Column(db.Integer)
    price_cents = db.Column(db.Integer)  # store in cents to avoid float
    stock = db.Column(db.Integer, default=0)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "producer": self.producer,
            "region": self.region,
            "country": self.country,
            "variety": self.variety,
            "year": self.year,
            "price_cents": self.price_cents,
            "stock": self.stock,
            "description": self.description,
            "image_url": self.image_url,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
