"""Testing helpers for the FastAPI application."""

from fastapi.testclient import TestClient

from app_server.main import create_app


def web_client() -> TestClient:
    """Return a test client for a freshly created application."""
    return TestClient(create_app())
