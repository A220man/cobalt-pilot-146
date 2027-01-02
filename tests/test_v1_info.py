"""Test for GET /v1/info and /v1/vm endpoints."""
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


def test_v1_vm_returns_spec():
    """GET /v1/vm returns the virtual machine specification."""
    response = client.get("/v1/vm")
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, dict)
    assert body["id"] == "vm-1"
    assert body["name"] == "default"
    assert body["cpu_cores"] == 1
    assert body["memory_mb"] == 512
    assert body["disk_mb"] == 2048
    assert body["network"] == "isolated"
    assert body["state"] == "stopped"

def test_v1_info_description_from_readme():
    """Response description comes from README and matches expected text."""
    from app.api.v1.routes import DESCRIPTION, DEFAULT_V1_INFO_DESCRIPTION
    response = client.get("/v1/info")
    body = response.json()
    # Description should be the extracted README text, not the default
    assert body["description"] == DESCRIPTION
    assert body["description"] == "Open-source Grok Bot alternative with a virtual machine that bots can use."
