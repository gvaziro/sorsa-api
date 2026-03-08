"""Custom exceptions used by the Sorsa API SDK."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class ErrorPayload:
    """Normalized error payload returned by the API."""

    message: str
    details: dict[str, Any] | None = None


class SorsaError(Exception):
    """Base exception for all SDK-related errors."""

    def __init__(
        self,
        message: str,
        *,
        status_code: int | None = None,
        payload: ErrorPayload | None = None,
        response_text: str | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.payload = payload
        self.response_text = response_text


class SorsaBadRequestError(SorsaError):
    """Raised when the request is invalid (HTTP 400)."""


class SorsaAuthError(SorsaError):
    """Raised when the API key is invalid or unauthorized (HTTP 401/403)."""


class SorsaNotFoundError(SorsaError):
    """Raised when a resource cannot be found (HTTP 404)."""


class SorsaRateLimitError(SorsaError):
    """Raised when rate limits are exceeded (HTTP 429)."""


class SorsaServerError(SorsaError):
    """Raised when the remote API returns a 5xx error."""

