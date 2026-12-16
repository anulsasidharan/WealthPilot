"""Structured JSON logging. Never log SIN, account numbers, income amounts or tokens."""

import json
import logging
import sys
from datetime import UTC, datetime

from app.core.request_context import request_id_ctx

# Only these `extra` fields are emitted; anything else is dropped to avoid leaking PII.
_ALLOWED_EXTRA = ("method", "path", "status", "duration_ms", "error_code", "exc_type", "trace")


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, object] = {
            "timestamp": datetime.fromtimestamp(record.created, tz=UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "request_id": getattr(record, "request_id", None) or request_id_ctx.get(),
        }
        for key in _ALLOWED_EXTRA:
            if hasattr(record, key):
                payload[key] = getattr(record, key)
        return json.dumps(payload, default=str)


def configure_logging(level: str = "INFO") -> None:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    root = logging.getLogger()
    root.handlers = [handler]
    root.setLevel(level)
    # uvicorn's own access log would duplicate (and bypass) our request log.
    logging.getLogger("uvicorn.access").disabled = True
