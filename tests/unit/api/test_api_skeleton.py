"""P1-2 (NFR-9): health route, request-id, error envelope, JSON logging."""

import json
import logging

import pytest
from app.core.errors import NotFound, register_exception_handlers
from app.core.logging import JsonFormatter
from app.core.request_context import RequestIdMiddleware
from app.main import create_app
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel


class _Body(BaseModel):
    amount: str


@pytest.fixture
def client() -> TestClient:
    app = create_app()

    @app.get("/_missing")
    async def missing() -> None:
        raise NotFound("Thing not found.", {"id": "x"})

    @app.get("/_boom")
    async def boom() -> None:
        raise RuntimeError("secret income " + "123456" + ".78")

    @app.post("/_body")
    async def body(payload: _Body) -> _Body:
        return payload

    return TestClient(app, raise_server_exceptions=False)


def test_health_ok_and_request_id_generated(client: TestClient) -> None:
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert len(r.headers["X-Request-ID"]) == 32


def test_inbound_request_id_echoed_and_bad_one_replaced(client: TestClient) -> None:
    assert (
        client.get("/health", headers={"X-Request-ID": "abc-12345678"}).headers["X-Request-ID"]
        == "abc-12345678"
    )
    bad = client.get("/health", headers={"X-Request-ID": "bad id\twith junk"})
    assert bad.headers["X-Request-ID"] != "bad id\twith junk"


def test_domain_error_envelope(client: TestClient) -> None:
    r = client.get("/_missing", headers={"X-Request-ID": "req-12345678"})
    assert r.status_code == 404
    assert r.json() == {
        "error": {
            "code": "NOT_FOUND",
            "message": "Thing not found.",
            "details": {"id": "x"},
            "request_id": "req-12345678",
        }
    }


def test_unknown_route_uses_envelope(client: TestClient) -> None:
    r = client.get("/nope")
    assert r.status_code == 404
    assert r.json()["error"]["code"] == "NOT_FOUND"


def test_validation_error_is_400_and_does_not_echo_input(client: TestClient) -> None:
    r = client.post("/_body", json={"amount": 12345.67, "extra": "SIN 123-456-789"})
    assert r.status_code == 400
    err = r.json()["error"]
    assert err["code"] == "VALIDATION_ERROR"
    assert "12345.67" not in r.text
    assert "123-456-789" not in r.text


def test_unhandled_error_hides_message_and_keeps_request_id(
    client: TestClient, caplog: pytest.LogCaptureFixture
) -> None:
    with caplog.at_level(logging.ERROR):
        r = client.get("/_boom")
    assert r.status_code == 500
    err = r.json()["error"]
    assert err["code"] == "INTERNAL_ERROR"
    assert err["request_id"] == r.headers["X-Request-ID"]
    assert "123456.78" not in r.text
    logged = JsonFormatter().format(caplog.records[-1])
    assert "123456.78" not in logged
    assert json.loads(logged)["request_id"] == err["request_id"]


def test_json_formatter_drops_unlisted_extras() -> None:
    record = logging.LogRecord("x", logging.INFO, __file__, 1, "msg", None, None)
    record.income = "100000.00"
    record.status = 200
    out = json.loads(JsonFormatter().format(record))
    assert out["status"] == 200
    assert "income" not in out
    assert {"timestamp", "level", "logger", "message", "request_id"} <= out.keys()


def test_middleware_alone_sets_scope_state() -> None:
    app = FastAPI()
    app.add_middleware(RequestIdMiddleware)
    register_exception_handlers(app)

    @app.get("/x")
    async def x() -> dict[str, str]:
        return {}

    assert "X-Request-ID" in TestClient(app).get("/x").headers
