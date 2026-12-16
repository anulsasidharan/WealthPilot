"""Typed domain exceptions and the API error envelope (docs/API_SPEC.md)."""

import logging
import traceback
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.request_context import REQUEST_ID_HEADER, get_request_id

_log = logging.getLogger("app.errors")


class DomainError(Exception):
    """Base for errors that map to a documented API error code."""

    code = "INTERNAL_ERROR"
    status_code = 500

    def __init__(self, message: str, details: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.details = details or {}


class ValidationFailed(DomainError):
    code = "VALIDATION_ERROR"
    status_code = 400


class Unauthenticated(DomainError):
    code = "UNAUTHENTICATED"
    status_code = 401


class Forbidden(DomainError):
    code = "FORBIDDEN"
    status_code = 403


class NotFound(DomainError):
    code = "NOT_FOUND"
    status_code = 404


class RateLimited(DomainError):
    code = "RATE_LIMITED"
    status_code = 429


_HTTP_STATUS_CODES = {
    400: "VALIDATION_ERROR",
    401: "UNAUTHENTICATED",
    403: "FORBIDDEN",
    404: "NOT_FOUND",
    413: "FILE_TOO_LARGE",
    415: "UNSUPPORTED_MEDIA_TYPE",
    429: "RATE_LIMITED",
}


def error_response(
    request: Request,
    status_code: int,
    code: str,
    message: str,
    details: dict[str, Any] | None = None,
) -> JSONResponse:
    request_id = get_request_id(request.scope)
    headers = {REQUEST_ID_HEADER: request_id} if request_id else None
    body = {
        "error": {
            "code": code,
            "message": message,
            "details": details or {},
            "request_id": request_id,
        }
    }
    return JSONResponse(status_code=status_code, content=body, headers=headers)


async def _domain_error_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, DomainError)
    return error_response(request, exc.status_code, exc.code, exc.message, exc.details)


async def _validation_error_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, RequestValidationError)
    # Drop `input`/`ctx`: they echo user-supplied values, which may be sensitive.
    errors = [
        {"loc": [str(p) for p in e["loc"]], "msg": e["msg"], "type": e["type"]}
        for e in exc.errors()
    ]
    return error_response(
        request, 400, "VALIDATION_ERROR", "Request validation failed.", {"errors": errors}
    )


async def _http_error_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, StarletteHTTPException)
    code = _HTTP_STATUS_CODES.get(exc.status_code, "INTERNAL_ERROR")
    message = str(exc.detail) if exc.status_code < 500 else "Internal server error."
    return error_response(request, exc.status_code, code, message)


async def _unhandled_error_handler(request: Request, exc: Exception) -> JSONResponse:
    # Log type and stack frames only; the exception message may contain user data.
    _log.error(
        "unhandled exception",
        extra={
            "exc_type": type(exc).__name__,
            "trace": "".join(traceback.format_tb(exc.__traceback__)),
            "error_code": "INTERNAL_ERROR",
            # The request-id contextvar is already reset when this outermost handler runs.
            "request_id": get_request_id(request.scope),
        },
    )
    return error_response(request, 500, "INTERNAL_ERROR", "Internal server error.")


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(DomainError, _domain_error_handler)
    app.add_exception_handler(RequestValidationError, _validation_error_handler)
    app.add_exception_handler(StarletteHTTPException, _http_error_handler)
    app.add_exception_handler(Exception, _unhandled_error_handler)
