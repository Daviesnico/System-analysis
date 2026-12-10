"""Compatibility entry point for deployments expecting app.main:app."""
from . import create_app
app = create_app()
