"""Verification endpoints."""

from __future__ import annotations

from ..models import CommentCheck, CommunityMemberCheck, FollowCheck, QuoteCheck, RetweetCheck
from ._base import AsyncBaseEndpoint, BaseEndpoint


class VerificationEndpoint(BaseEndpoint):
    """Synchronous verification endpoints."""

    def check_comment(
        self,
        *,
        tweet_link: str,
        user_handle: str | None = None,
        user_id: str | None = None,
    ) -> CommentCheck:
        params = self._clean_params({"tweet_link": tweet_link, "user_handle": user_handle, "user_id": user_id})
        payload = self._transport.get("/check-comment", params=params)
        return CommentCheck.model_validate(payload)

    def check_follow(
        self,
        *,
        project_handle: str | None = None,
        project_id: str | None = None,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> FollowCheck:
        body = self._clean_params(
            {
                "project_handle": project_handle,
                "project_id": project_id,
                "user_link": user_link,
                "username": username,
                "user_id": user_id,
            }
        )
        payload = self._transport.post("/check-follow", body=body)
        return FollowCheck.model_validate(payload)

    def check_quoted(
        self,
        *,
        tweet_link: str,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> QuoteCheck:
        body = self._clean_params(
            {
                "tweet_link": tweet_link,
                "user_link": user_link,
                "username": username,
                "user_id": user_id,
            }
        )
        payload = self._transport.post("/check-quoted", body=body)
        return QuoteCheck.model_validate(payload)

    def check_retweet(
        self,
        *,
        tweet_link: str,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        next_cursor: str | None = None,
    ) -> RetweetCheck:
        body = self._clean_params(
            {
                "tweet_link": tweet_link,
                "user_link": user_link,
                "username": username,
                "user_id": user_id,
                "next_cursor": next_cursor,
            }
        )
        payload = self._transport.post("/check-retweet", body=body)
        return RetweetCheck.model_validate(payload)

    def check_community_member(
        self,
        *,
        community_id: str,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> CommunityMemberCheck:
        body = self._clean_params(
            {
                "community_id": community_id,
                "user_link": user_link,
                "username": username,
                "user_id": user_id,
            }
        )
        payload = self._transport.post("/check-community-member", body=body)
        return CommunityMemberCheck.model_validate(payload)


class AsyncVerificationEndpoint(AsyncBaseEndpoint):
    """Asynchronous verification endpoints."""

    async def check_comment(
        self,
        *,
        tweet_link: str,
        user_handle: str | None = None,
        user_id: str | None = None,
    ) -> CommentCheck:
        params = self._clean_params({"tweet_link": tweet_link, "user_handle": user_handle, "user_id": user_id})
        payload = await self._transport.get("/check-comment", params=params)
        return CommentCheck.model_validate(payload)

    async def check_follow(
        self,
        *,
        project_handle: str | None = None,
        project_id: str | None = None,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> FollowCheck:
        body = self._clean_params(
            {
                "project_handle": project_handle,
                "project_id": project_id,
                "user_link": user_link,
                "username": username,
                "user_id": user_id,
            }
        )
        payload = await self._transport.post("/check-follow", body=body)
        return FollowCheck.model_validate(payload)

    async def check_quoted(
        self,
        *,
        tweet_link: str,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> QuoteCheck:
        body = self._clean_params(
            {
                "tweet_link": tweet_link,
                "user_link": user_link,
                "username": username,
                "user_id": user_id,
            }
        )
        payload = await self._transport.post("/check-quoted", body=body)
        return QuoteCheck.model_validate(payload)

    async def check_retweet(
        self,
        *,
        tweet_link: str,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
        next_cursor: str | None = None,
    ) -> RetweetCheck:
        body = self._clean_params(
            {
                "tweet_link": tweet_link,
                "user_link": user_link,
                "username": username,
                "user_id": user_id,
                "next_cursor": next_cursor,
            }
        )
        payload = await self._transport.post("/check-retweet", body=body)
        return RetweetCheck.model_validate(payload)

    async def check_community_member(
        self,
        *,
        community_id: str,
        user_link: str | None = None,
        username: str | None = None,
        user_id: str | None = None,
    ) -> CommunityMemberCheck:
        body = self._clean_params(
            {
                "community_id": community_id,
                "user_link": user_link,
                "username": username,
                "user_id": user_id,
            }
        )
        payload = await self._transport.post("/check-community-member", body=body)
        return CommunityMemberCheck.model_validate(payload)

