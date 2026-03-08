"""HTTP transport layer for sync and async SDK clients."""

from __future__ import annotations

from typing import Any

import httpx

from .exceptions import (
    ErrorPayload,
    SorsaAuthError,
    SorsaBadRequestError,
    SorsaError,
    SorsaNotFoundError,
    SorsaRateLimitError,
    SorsaServerError,
)

JsonValue = dict[str, Any] | list[Any]


def _extract_error_payload(response: httpx.Response) -> ErrorPayload:
    """Extract a normalized API error payload from response body."""
    message = response.text or "Unknown API error"
    details: dict[str, Any] | None = None

    try:
        data = response.json()
        if isinstance(data, dict):
            message = str(data.get("message", message))
            details = data
    except ValueError:
        pass

    return ErrorPayload(message=message, details=details)


def _raise_for_status(response: httpx.Response) -> None:
    """Raise a typed SDK error based on status code."""
    if 200 <= response.status_code < 300:
        return

    payload = _extract_error_payload(response)
    kwargs = {
        "status_code": response.status_code,
        "payload": payload,
        "response_text": response.text,
    }

    if response.status_code == 400:
        raise SorsaBadRequestError(payload.message, **kwargs)
    if response.status_code in {401, 403}:
        raise SorsaAuthError(payload.message, **kwargs)
    if response.status_code == 404:
        raise SorsaNotFoundError(payload.message, **kwargs)
    if response.status_code == 429:
        raise SorsaRateLimitError(payload.message, **kwargs)
    if 500 <= response.status_code < 600:
        raise SorsaServerError(payload.message, **kwargs)

    raise SorsaError(payload.message, **kwargs)


class SyncTransport:
    """Synchronous HTTP transport backed by httpx.Client."""

    def __init__(self, api_key: str, base_url: str, timeout: float) -> None:
        self._client = httpx.Client(
            base_url=base_url.rstrip("/"),
            timeout=timeout,
            headers={"ApiKey": api_key},
        )

    def get(self, path: str, params: dict[str, Any] | None = None) -> JsonValue:
        """Send GET request and return parsed JSON payload."""
        try:
            response = self._client.get(path, params=params)
        except httpx.HTTPError as exc:
            raise SorsaError(str(exc)) from exc
        _raise_for_status(response)
        return response.json()

    def post(self, path: str, body: dict[str, Any] | None = None) -> JsonValue:
        """Send POST request and return parsed JSON payload."""
        try:
            response = self._client.post(path, json=body or {})
        except httpx.HTTPError as exc:
            raise SorsaError(str(exc)) from exc
        _raise_for_status(response)
        return response.json()

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._client.close()


class AsyncTransport:
    """Asynchronous HTTP transport backed by httpx.AsyncClient."""

    def __init__(self, api_key: str, base_url: str, timeout: float) -> None:
        self._client = httpx.AsyncClient(
            base_url=base_url.rstrip("/"),
            timeout=timeout,
            headers={"ApiKey": api_key},
        )

    async def get(self, path: str, params: dict[str, Any] | None = None) -> JsonValue:
        """Send async GET request and return parsed JSON payload."""
        try:
            response = await self._client.get(path, params=params)
        except httpx.HTTPError as exc:
            raise SorsaError(str(exc)) from exc
        _raise_for_status(response)
        return response.json()

    async def post(self, path: str, body: dict[str, Any] | None = None) -> JsonValue:
        """Send async POST request and return parsed JSON payload."""
        try:
            response = await self._client.post(path, json=body or {})
        except httpx.HTTPError as exc:
            raise SorsaError(str(exc)) from exc
        _raise_for_status(response)
        return response.json()

    async def aclose(self) -> None:
        """Close the underlying async HTTP client."""
        await self._client.aclose()

