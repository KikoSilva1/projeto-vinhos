"""WSGI entry point for Gunicorn (Railway)."""
from app import create_app

app = create_app()
