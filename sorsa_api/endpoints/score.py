"""Score and analytics endpoints."""

from __future__ import annotations

from typing import Any

from .._pagination import AsyncPaginator, SyncPaginator
from ..models import Follower, FollowersResponse, FollowersStats, Score, ScoreChanges
from ._base import AsyncBaseEndpoint, BaseEndpoint


class ScoreEndpoint(BaseEndpoint):
    """Synchronous score/analytics endpoints."""

    def get_score(
        self,
        *,
        link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> Score:
        params = self._clean_params({"link": link, "username": username, "user_id": user_id})
        payload = self._transport.get("/score", params=params)
        return Score.model_validate(payload)

    def get_score_changes(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> ScoreChanges:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = self._transport.get("/score-changes", params=params)
        return ScoreChanges.model_validate(payload)

    def get_followers_stats(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> FollowersStats:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = self._transport.get("/followers-stats", params=params)
        return FollowersStats.model_validate(payload)

    def get_new_followers_7d(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> FollowersResponse | list[Follower]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/new-followers-7d",
                    params=self._clean_params(
                        {
                            "user_link": user_link,
                            "username": username,
                            "user_id": user_id,
                            "cursor": next_cursor,
                        }
                    ),
                ),
                items_key="users",
                limit=limit,
            )
            return [Follower.model_validate(item) for item in paginator]
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id, "cursor": cursor})
        payload = self._transport.get("/new-followers-7d", params=params)
        return FollowersResponse.model_validate(payload)

    def get_new_following_7d(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> FollowersResponse | list[Follower]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/new-following-7d",
                    params=self._clean_params(
                        {
                            "user_link": user_link,
                            "username": username,
                            "user_id": user_id,
                            "cursor": next_cursor,
                        }
                    ),
                ),
                items_key="users",
                limit=limit,
            )
            return [Follower.model_validate(item) for item in paginator]
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id, "cursor": cursor})
        payload = self._transport.get("/new-following-7d", params=params)
        return FollowersResponse.model_validate(payload)

    def get_top_followers(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> FollowersResponse:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = self._transport.get("/top-followers", params=params)
        return FollowersResponse.model_validate(payload)

    def get_top_following(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> FollowersResponse:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = self._transport.get("/top-following", params=params)
        return FollowersResponse.model_validate(payload)


class AsyncScoreEndpoint(AsyncBaseEndpoint):
    """Asynchronous score/analytics endpoints."""

    async def get_score(
        self,
        *,
        link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> Score:
        params = self._clean_params({"link": link, "username": username, "user_id": user_id})
        payload = await self._transport.get("/score", params=params)
        return Score.model_validate(payload)

    async def get_score_changes(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> ScoreChanges:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = await self._transport.get("/score-changes", params=params)
        return ScoreChanges.model_validate(payload)

    async def get_followers_stats(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> FollowersStats:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = await self._transport.get("/followers-stats", params=params)
        return FollowersStats.model_validate(payload)

    async def get_new_followers_7d(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> FollowersResponse | list[Follower]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/new-followers-7d",
                    params=self._clean_params(
                        {
                            "user_link": user_link,
                            "username": username,
                            "user_id": user_id,
                            "cursor": next_cursor,
                        }
                    ),
                ),
                items_key="users",
                limit=limit,
            )
            return [Follower.model_validate(item) async for item in paginator]
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id, "cursor": cursor})
        payload = await self._transport.get("/new-followers-7d", params=params)
        return FollowersResponse.model_validate(payload)

    async def get_new_following_7d(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> FollowersResponse | list[Follower]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/new-following-7d",
                    params=self._clean_params(
                        {
                            "user_link": user_link,
                            "username": username,
                            "user_id": user_id,
                            "cursor": next_cursor,
                        }
                    ),
                ),
                items_key="users",
                limit=limit,
            )
            return [Follower.model_validate(item) async for item in paginator]
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id, "cursor": cursor})
        payload = await self._transport.get("/new-following-7d", params=params)
        return FollowersResponse.model_validate(payload)

    async def get_top_followers(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> FollowersResponse:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = await self._transport.get("/top-followers", params=params)
        return FollowersResponse.model_validate(payload)

    async def get_top_following(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> FollowersResponse:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = await self._transport.get("/top-following", params=params)
        return FollowersResponse.model_validate(payload)

