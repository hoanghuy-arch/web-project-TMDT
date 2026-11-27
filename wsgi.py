"""Điểm khởi chạy WSGI cho Gunicorn: `gunicorn wsgi:app`."""
from app import create_app

app = create_app()
