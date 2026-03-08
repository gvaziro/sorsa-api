"""Technical utility endpoints."""

from __future__ import annotations

from ..models import HandleResponse, IdResponse, KeyUsageInfo
from ._base import AsyncBaseEndpoint, BaseEndpoint


class TechnicalEndpoint(BaseEndpoint):
    """Synchronous technical endpoints."""

    def username_to_id(self, *, user_handle: str) -> IdResponse:
        payload = self._transport.get(f"/username-to-id/{user_handle}")
        return IdResponse.model_validate(payload)

    def id_to_username(self, *, user_id: str) -> HandleResponse:
        payload = self._transport.get(f"/id-to-username/{user_id}")
        return HandleResponse.model_validate(payload)

    def link_to_id(self, *, link: str) -> IdResponse:
        payload = self._transport.get("/link-to-id", params={"link": link})
        return IdResponse.model_validate(payload)

    def key_usage_info(self) -> KeyUsageInfo:
        payload = self._transport.get("/key-usage-info")
        return KeyUsageInfo.model_validate(payload)


class AsyncTechnicalEndpoint(AsyncBaseEndpoint):
    """Asynchronous technical endpoints."""

    async def username_to_id(self, *, user_handle: str) -> IdResponse:
        payload = await self._transport.get(f"/username-to-id/{user_handle}")
        return IdResponse.model_validate(payload)

    async def id_to_username(self, *, user_id: str) -> HandleResponse:
        payload = await self._transport.get(f"/id-to-username/{user_id}")
        return HandleResponse.model_validate(payload)

    async def link_to_id(self, *, link: str) -> IdResponse:
        payload = await self._transport.get("/link-to-id", params={"link": link})
        return IdResponse.model_validate(payload)

    async def key_usage_info(self) -> KeyUsageInfo:
        payload = await self._transport.get("/key-usage-info")
        return KeyUsageInfo.model_validate(payload)

