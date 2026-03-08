"""Base endpoint utilities shared by all endpoint groups."""

from __future__ import annotations

from typing import Any


class BaseEndpoint:
    """Base class for sync endpoint groups."""

    def __init__(self, transport: Any) -> None:
        self._transport = transport

    @staticmethod
    def _clean_params(data: dict[str, Any]) -> dict[str, Any]:
        return {key: value for key, value in data.items() if value is not None}


class AsyncBaseEndpoint:
    """Base class for async endpoint groups."""

    def __init__(self, transport: Any) -> None:
        self._transport = transport

    @staticmethod
    def _clean_params(data: dict[str, Any]) -> dict[str, Any]:
        return {key: value for key, value in data.items() if value is not None}

