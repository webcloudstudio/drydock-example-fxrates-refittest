import warnings

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app_server.main import app, create_app
from app_server.testing import web_client


def test_create_app_returns_fastapi_instance() -> None:
    assert isinstance(create_app(), FastAPI)


def test_module_app_is_fastapi_instance() -> None:
    assert isinstance(app, FastAPI)


def test_web_client_returns_test_client() -> None:
    client = web_client()
    assert isinstance(client, TestClient)


def test_factory_exposes_openapi_before_feature_routes() -> None:
    application = create_app()
    assert application.openapi_url is not None


def test_web_client_can_make_request_without_deprecation_warnings() -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("error", DeprecationWarning)
        response = web_client().get("/openapi.json")
    assert response.status_code == 200
    assert isinstance(response.json(), dict)
