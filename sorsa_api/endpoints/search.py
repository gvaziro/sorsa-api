"""Search endpoints."""

from __future__ import annotations

from ..models import TweetsResponse, UsersResponse
from ._base import AsyncBaseEndpoint, BaseEndpoint


class SearchEndpoint(BaseEndpoint):
    """Synchronous search endpoints."""

    def search_tweets(
        self,
        *,
        query: str,
        order: str | None = None,
        next_cursor: str | None = None,
    ) -> TweetsResponse:
        body = self._clean_params({"query": query, "order": order, "next_cursor": next_cursor})
        payload = self._transport.post("/search-tweets", body=body)
        return TweetsResponse.model_validate(payload)

    def mentions(
        self,
        *,
        query: str,
        order: str | None = None,
        min_likes: int | None = None,
        min_replies: int | None = None,
        min_retweets: int | None = None,
        since_date: str | None = None,
        until_date: str | None = None,
        next_cursor: str | None = None,
    ) -> TweetsResponse:
        body = self._clean_params(
            {
                "query": query,
                "order": order,
                "min_likes": min_likes,
                "min_replies": min_replies,
                "min_retweets": min_retweets,
                "since_date": since_date,
                "until_date": until_date,
                "next_cursor": next_cursor,
            }
        )
        payload = self._transport.post("/mentions", body=body)
        return TweetsResponse.model_validate(payload)

    def search_users(self, *, query: str, next_cursor: str | None = None) -> UsersResponse:
        body = self._clean_params({"query": query, "next_cursor": next_cursor})
        payload = self._transport.post("/search-users", body=body)
        return UsersResponse.model_validate(payload)


class AsyncSearchEndpoint(AsyncBaseEndpoint):
    """Asynchronous search endpoints."""

    async def search_tweets(
        self,
        *,
        query: str,
        order: str | None = None,
        next_cursor: str | None = None,
    ) -> TweetsResponse:
        body = self._clean_params({"query": query, "order": order, "next_cursor": next_cursor})
        payload = await self._transport.post("/search-tweets", body=body)
        return TweetsResponse.model_validate(payload)

    async def mentions(
        self,
        *,
        query: str,
        order: str | None = None,
        min_likes: int | None = None,
        min_replies: int | None = None,
        min_retweets: int | None = None,
        since_date: str | None = None,
        until_date: str | None = None,
        next_cursor: str | None = None,
    ) -> TweetsResponse:
        body = self._clean_params(
            {
                "query": query,
                "order": order,
                "min_likes": min_likes,
                "min_replies": min_replies,
                "min_retweets": min_retweets,
                "since_date": since_date,
                "until_date": until_date,
                "next_cursor": next_cursor,
            }
        )
        payload = await self._transport.post("/mentions", body=body)
        return TweetsResponse.model_validate(payload)

    async def search_users(self, *, query: str, next_cursor: str | None = None) -> UsersResponse:
        body = self._clean_params({"query": query, "next_cursor": next_cursor})
        payload = await self._transport.post("/search-users", body=body)
        return UsersResponse.model_validate(payload)

