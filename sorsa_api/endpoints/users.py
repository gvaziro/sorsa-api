"""Users endpoints."""

from __future__ import annotations

from typing import Any

from .._pagination import AsyncPaginator, SyncPaginator
from ..models import AboutInfo, User, UsersResponse
from ._base import AsyncBaseEndpoint, BaseEndpoint


class UsersEndpoint(BaseEndpoint):
    """Synchronous users endpoints."""

    def get_about(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> AboutInfo:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = self._transport.get("/about", params=params)
        return AboutInfo.model_validate(payload)

    def get_info(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> User:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = self._transport.get("/info", params=params)
        return User.model_validate(payload)

    def get_info_batch(
        self,
        *,
        usernames: list[str] | None = None,
        user_ids: list[str] | None = None,
    ) -> UsersResponse:
        params = self._clean_params({"usernames": usernames, "user_ids": user_ids})
        payload = self._transport.get("/info-batch", params=params)
        return UsersResponse.model_validate(payload)

    def get_followers(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/followers",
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
            return [User.model_validate(item) for item in paginator]
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id, "cursor": cursor})
        payload = self._transport.get("/followers", params=params)
        return UsersResponse.model_validate(payload)

    def get_follows(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/follows",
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
            return [User.model_validate(item) for item in paginator]
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id, "cursor": cursor})
        payload = self._transport.get("/follows", params=params)
        return UsersResponse.model_validate(payload)

    def get_verified_followers(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = SyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/verified-followers",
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
            return [User.model_validate(item) for item in paginator]
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id, "cursor": cursor})
        payload = self._transport.get("/verified-followers", params=params)
        return UsersResponse.model_validate(payload)


class AsyncUsersEndpoint(AsyncBaseEndpoint):
    """Asynchronous users endpoints."""

    async def get_about(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> AboutInfo:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = await self._transport.get("/about", params=params)
        return AboutInfo.model_validate(payload)

    async def get_info(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> User:
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id})
        payload = await self._transport.get("/info", params=params)
        return User.model_validate(payload)

    async def get_info_batch(
        self,
        *,
        usernames: list[str] | None = None,
        user_ids: list[str] | None = None,
    ) -> UsersResponse:
        params = self._clean_params({"usernames": usernames, "user_ids": user_ids})
        payload = await self._transport.get("/info-batch", params=params)
        return UsersResponse.model_validate(payload)

    async def get_followers(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/followers",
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
            return [User.model_validate(item) async for item in paginator]
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id, "cursor": cursor})
        payload = await self._transport.get("/followers", params=params)
        return UsersResponse.model_validate(payload)

    async def get_follows(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/follows",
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
            return [User.model_validate(item) async for item in paginator]
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id, "cursor": cursor})
        payload = await self._transport.get("/follows", params=params)
        return UsersResponse.model_validate(payload)

    async def get_verified_followers(
        self,
        *,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        cursor: str | None = None,
        auto_paginate: bool = False,
        limit: int | None = None,
    ) -> UsersResponse | list[User]:
        if auto_paginate:
            paginator = AsyncPaginator[dict[str, Any]](
                fetch_page=lambda next_cursor: self._transport.get(
                    "/verified-followers",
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
            return [User.model_validate(item) async for item in paginator]
        params = self._clean_params({"user_link": user_link, "username": username, "user_id": user_id, "cursor": cursor})
        payload = await self._transport.get("/verified-followers", params=params)
        return UsersResponse.model_validate(payload)

