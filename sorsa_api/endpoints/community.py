"""Community endpoints."""

from __future__ import annotations

from typing import Any

from .._pagination import AsyncPaginator, SyncPaginator
from ..models import Tweet, TweetsResponse, User, UsersResponse
from ._base import AsyncBaseEndpoint, BaseEndpoint


class CommunityEndpoint(BaseEndpoint):
    """Synchronous community endpoints."""

    def get_members(
        self,
        *,
        community_link: str,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/community-members",
                    body={"community_link": community_link, "next_cursor": cursor},
                ),
                items_key="users",
                limit=limit,
            )
            return [User.model_validate(item) for item in paginator]
        payload = self._transport.post(
            "/community-members",
            body={"community_link": community_link, "next_cursor": next_cursor},
        )
        return UsersResponse.model_validate(payload)

    def get_tweets(
        self,
        *,
        community_id: str,
        order_by: str | None = None,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/community-tweets",
                    body=self._clean_params(
                        {
                            "community_id": community_id,
                            "order_by": order_by,
                            "next_cursor": cursor,
                        }
                    ),
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) for item in paginator]
        payload = self._transport.post(
            "/community-tweets",
            body=self._clean_params(
                {
                    "community_id": community_id,
                    "order_by": order_by,
                    "next_cursor": next_cursor,
                }
            ),
        )
        return TweetsResponse.model_validate(payload)

    def search_tweets(
        self,
        *,
        community_link: str,
        query: str,
        order_by: str | None = None,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/community-search-tweets",
                    body=self._clean_params(
                        {
                            "community_link": community_link,
                            "query": query,
                            "order_by": order_by,
                            "next_cursor": cursor,
                        }
                    ),
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) for item in paginator]
        payload = self._transport.post(
            "/community-search-tweets",
            body=self._clean_params(
                {
                    "community_link": community_link,
                    "query": query,
                    "order_by": order_by,
                    "next_cursor": next_cursor,
                }
            ),
        )
        return TweetsResponse.model_validate(payload)


class AsyncCommunityEndpoint(AsyncBaseEndpoint):
    """Asynchronous community endpoints."""

    async def get_members(
        self,
        *,
        community_link: str,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/community-members",
                    body={"community_link": community_link, "next_cursor": cursor},
                ),
                items_key="users",
                limit=limit,
            )
            return [User.model_validate(item) async for item in paginator]
        payload = await self._transport.post(
            "/community-members",
            body={"community_link": community_link, "next_cursor": next_cursor},
        )
        return UsersResponse.model_validate(payload)

    async def get_tweets(
        self,
        *,
        community_id: str,
        order_by: str | None = None,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/community-tweets",
                    body=self._clean_params(
                        {
                            "community_id": community_id,
                            "order_by": order_by,
                            "next_cursor": cursor,
                        }
                    ),
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) async for item in paginator]
        payload = await self._transport.post(
            "/community-tweets",
            body=self._clean_params(
                {
                    "community_id": community_id,
                    "order_by": order_by,
                    "next_cursor": next_cursor,
                }
            ),
        )
        return TweetsResponse.model_validate(payload)

    async def search_tweets(
        self,
        *,
        community_link: str,
        query: str,
        order_by: str | None = None,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/community-search-tweets",
                    body=self._clean_params(
                        {
                            "community_link": community_link,
                            "query": query,
                            "order_by": order_by,
                            "next_cursor": cursor,
                        }
                    ),
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) async for item in paginator]
        payload = await self._transport.post(
            "/community-search-tweets",
            body=self._clean_params(
                {
                    "community_link": community_link,
                    "query": query,
                    "order_by": order_by,
                    "next_cursor": next_cursor,
                }
            ),
        )
        return TweetsResponse.model_validate(payload)

