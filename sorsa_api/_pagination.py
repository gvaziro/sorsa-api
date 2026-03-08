"""Pagination helpers for sync and async endpoints."""

from __future__ import annotations

from collections.abc import AsyncIterator, Callable, Iterator
from typing import Any, Generic, TypeVar

T = TypeVar("T")


class SyncPaginator(Generic[T]):
    """Iterates API results across pages using next_cursor tokens."""

    def __init__(
        self,
        *,
        fetch_page: Callable[[str | None], dict[str, Any]],
        items_key: str,
        limit: int | None = None,
    ) -> None:
        self._fetch_page = fetch_page
        self._items_key = items_key
        self._limit = limit

    def __iter__(self) -> Iterator[T]:
        cursor: str | None = None
        emitted = 0

        while True:
            payload = self._fetch_page(cursor)
            items = payload.get(self._items_key, [])
            if not isinstance(items, list):
                items = []

            for item in items:
                if self._limit is not None and emitted >= self._limit:
                    return
                emitted += 1
                yield item

            next_cursor = payload.get("next_cursor") or payload.get("cursor")
            if not next_cursor:
                return
            cursor = str(next_cursor)


class AsyncPaginator(Generic[T]):
    """Asynchronously iterates API results across pages using next_cursor tokens."""

    def __init__(
        self,
        *,
        fetch_page: Callable[[str | None], Any],
        items_key: str,
        limit: int | None = None,
    ) -> None:
        self._fetch_page = fetch_page
        self._items_key = items_key
        self._limit = limit

    async def __aiter__(self) -> AsyncIterator[T]:
        cursor: str | None = None
        emitted = 0

        while True:
            payload = await self._fetch_page(cursor)
            items = payload.get(self._items_key, [])
            if not isinstance(items, list):
                items = []

            for item in items:
                if self._limit is not None and emitted >= self._limit:
                    return
                emitted += 1
                yield item

            next_cursor = payload.get("next_cursor") or payload.get("cursor")
            if not next_cursor:
                return
            cursor = str(next_cursor)

