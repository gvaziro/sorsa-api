"""List endpoints."""

from __future__ import annotations

from typing import Any

from .._pagination import AsyncPaginator, SyncPaginator
from ..models import Tweet, TweetsResponse, User, UsersResponse
from ._base import AsyncBaseEndpoint, BaseEndpoint


class ListsEndpoint(BaseEndpoint):
    """Synchronous list endpoints."""

    def get_members(self, *, list_id: str) -> UsersResponse:
        payload = self._transport.get("/list-members", params={"list_id": list_id})
        return UsersResponse.model_validate(payload)

    def get_followers(
        self,
        *,
        list_link: str,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.get(
                    "/list-followers",
                    params={"list_link": list_link, "next_cursor": cursor},
                ),
                items_key="users",
                limit=limit,
            )
            return [User.model_validate(item) for item in paginator]
        payload = self._transport.get("/list-followers", params={"list_link": list_link, "next_cursor": next_cursor})
        return UsersResponse.model_validate(payload)

    def get_tweets(
        self,
        *,
        list_id: str,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/list-tweets",
                    params={"list_id": list_id, "cursor": next_cursor},
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) for item in paginator]
        payload = self._transport.get("/list-tweets", params={"list_id": list_id, "cursor": cursor})
        return TweetsResponse.model_validate(payload)


class AsyncListsEndpoint(AsyncBaseEndpoint):
    """Asynchronous list endpoints."""

    async def get_members(self, *, list_id: str) -> UsersResponse:
        payload = await self._transport.get("/list-members", params={"list_id": list_id})
        return UsersResponse.model_validate(payload)

    async def get_followers(
        self,
        *,
        list_link: str,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.get(
                    "/list-followers",
                    params={"list_link": list_link, "next_cursor": cursor},
                ),
                items_key="users",
                limit=limit,
            )
            return [User.model_validate(item) async for item in paginator]
        payload = await self._transport.get("/list-followers", params={"list_link": list_link, "next_cursor": next_cursor})
        return UsersResponse.model_validate(payload)

    async def get_tweets(
        self,
        *,
        list_id: str,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/list-tweets",
                    params={"list_id": list_id, "cursor": next_cursor},
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) async for item in paginator]
        payload = await self._transport.get("/list-tweets", params={"list_id": list_id, "cursor": cursor})
        return TweetsResponse.model_validate(payload)

