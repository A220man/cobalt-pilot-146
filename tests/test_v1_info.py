"""Test for GET /v1/info endpoint."""
import json
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_v1_info_returns_json():
    """GET /v1/info returns JSON with service, version, and description."""
    response = client.get("/v1/info")
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, dict)
    assert "service" in body
    assert "version" in body
    assert "description" in body


def test_v1_info_service_name():
    """Response includes service name 'cobalt-pilot-146'."""
    response = client.get("/v1/info")
    body = response.json()
    assert body["service"] == "cobalt-pilot-146"


def test_v1_info_version():
    """Response includes version 'v1'."""
    response = client.get("/v1/info")
    body = response.json()
    assert body["version"] == "v1"


def test_v1_info_has_description():
    """Response includes description."""
    response = client.get("/v1/info")
    body = response.json()
    assert "description" in body
    assert len(body["description"]) > 0
