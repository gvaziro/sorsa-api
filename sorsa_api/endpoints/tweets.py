"""Tweets endpoints."""

from __future__ import annotations

from typing import Any

from .._pagination import AsyncPaginator, SyncPaginator
from ..models import Article, Tweet, TweetsBulkResponse, TweetsResponse, User, UsersResponse
from ._base import AsyncBaseEndpoint, BaseEndpoint


class TweetsEndpoint(BaseEndpoint):
    """Synchronous tweets endpoints."""

    def get_tweet_info(self, *, tweet_link: str) -> Tweet:
        payload = self._transport.post("/tweet-info", body={"tweet_link": tweet_link})
        return Tweet.model_validate(payload)

    def get_tweet_info_bulk(self, *, tweet_links: list[str]) -> TweetsBulkResponse:
        payload = self._transport.post("/tweet-info-bulk", body={"tweet_links": tweet_links})
        return TweetsBulkResponse.model_validate(payload)

    def get_user_tweets(
        self,
        *,
        link: str | None = None,
        user_id: str | None = None,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/user-tweets",
                    body=self._clean_params({"link": link, "user_id": user_id, "next_cursor": cursor}),
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) for item in paginator]
        payload = self._transport.post(
            "/user-tweets",
            body=self._clean_params({"link": link, "user_id": user_id, "next_cursor": next_cursor}),
        )
        return TweetsResponse.model_validate(payload)

    def get_comments(
        self,
        *,
        tweet_link: str,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/comments",
                    body={"tweet_link": tweet_link, "next_cursor": cursor},
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) for item in paginator]
        payload = self._transport.post("/comments", body={"tweet_link": tweet_link, "next_cursor": next_cursor})
        return TweetsResponse.model_validate(payload)

    def get_quotes(
        self,
        *,
        tweet_link: str,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/quotes",
                    body={"tweet_link": tweet_link, "next_cursor": cursor},
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) for item in paginator]
        payload = self._transport.post("/quotes", body={"tweet_link": tweet_link, "next_cursor": next_cursor})
        return TweetsResponse.model_validate(payload)

    def get_retweets(
        self,
        *,
        tweet_link: str,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/retweets",
                    body={"tweet_link": tweet_link, "next_cursor": cursor},
                ),
                items_key="users",
                limit=limit,
            )
            return [User.model_validate(item) for item in paginator]
        payload = self._transport.post("/retweets", body={"tweet_link": tweet_link, "next_cursor": next_cursor})
        return UsersResponse.model_validate(payload)

    def get_article(self, *, tweet_link: str) -> Article:
        payload = self._transport.post("/article", body={"tweet_link": tweet_link})
        return Article.model_validate(payload)


class AsyncTweetsEndpoint(AsyncBaseEndpoint):
    """Asynchronous tweets endpoints."""

    async def get_tweet_info(self, *, tweet_link: str) -> Tweet:
        payload = await self._transport.post("/tweet-info", body={"tweet_link": tweet_link})
        return Tweet.model_validate(payload)

    async def get_tweet_info_bulk(self, *, tweet_links: list[str]) -> TweetsBulkResponse:
        payload = await self._transport.post("/tweet-info-bulk", body={"tweet_links": tweet_links})
        return TweetsBulkResponse.model_validate(payload)

    async def get_user_tweets(
        self,
        *,
        link: str | None = None,
        user_id: str | None = None,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/user-tweets",
                    body=self._clean_params({"link": link, "user_id": user_id, "next_cursor": cursor}),
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) async for item in paginator]
        payload = await self._transport.post(
            "/user-tweets",
            body=self._clean_params({"link": link, "user_id": user_id, "next_cursor": next_cursor}),
        )
        return TweetsResponse.model_validate(payload)

    async def get_comments(
        self,
        *,
        tweet_link: str,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/comments",
                    body={"tweet_link": tweet_link, "next_cursor": cursor},
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) async for item in paginator]
        payload = await self._transport.post("/comments", body={"tweet_link": tweet_link, "next_cursor": next_cursor})
        return TweetsResponse.model_validate(payload)

    async def get_quotes(
        self,
        *,
        tweet_link: str,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> TweetsResponse | list[Tweet]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/quotes",
                    body={"tweet_link": tweet_link, "next_cursor": cursor},
                ),
                items_key="tweets",
                limit=limit,
            )
            return [Tweet.model_validate(item) async for item in paginator]
        payload = await self._transport.post("/quotes", body={"tweet_link": tweet_link, "next_cursor": next_cursor})
        return TweetsResponse.model_validate(payload)

    async def get_retweets(
        self,
        *,
        tweet_link: str,
        next_cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda cursor: self._transport.post(
                    "/retweets",
                    body={"tweet_link": tweet_link, "next_cursor": cursor},
                ),
                items_key="users",
                limit=limit,
            )
            return [User.model_validate(item) async for item in paginator]
        payload = await self._transport.post("/retweets", body={"tweet_link": tweet_link, "next_cursor": next_cursor})
        return UsersResponse.model_validate(payload)

    async def get_article(self, *, tweet_link: str) -> Article:
        payload = await self._transport.post("/article", body={"tweet_link": tweet_link})
        return Article.model_validate(payload)

