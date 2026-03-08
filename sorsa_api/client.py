"""High-level SDK clients for Sorsa API."""

from __future__ import annotations

from ._constants import BASE_URL, DEFAULT_TIMEOUT
from ._transport import AsyncTransport, SyncTransport
from .endpoints import (
    AsyncCommunityEndpoint,
    AsyncListsEndpoint,
    AsyncScoreEndpoint,
    AsyncSearchEndpoint,
    AsyncTechnicalEndpoint,
    AsyncTweetsEndpoint,
    AsyncUsersEndpoint,
    AsyncVerificationEndpoint,
    CommunityEndpoint,
    ListsEndpoint,
    ScoreEndpoint,
    SearchEndpoint,
    TechnicalEndpoint,
    TweetsEndpoint,
    UsersEndpoint,
    VerificationEndpoint,
)


class SorsaClient:
    """Synchronous API client."""

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
    ) -> None:
        self._transport = SyncTransport(api_key=api_key, base_url=base_url, timeout=timeout)
        self.users = UsersEndpoint(self._transport)
        self.tweets = TweetsEndpoint(self._transport)
        self.search = SearchEndpoint(self._transport)
        self.community = CommunityEndpoint(self._transport)
        self.verification = VerificationEndpoint(self._transport)
        self.score = ScoreEndpoint(self._transport)
        self.lists = ListsEndpoint(self._transport)
        self.technical = TechnicalEndpoint(self._transport)

    def close(self) -> None:
        """Close underlying transport resources."""
        self._transport.close()

    def __enter__(self) -> SorsaClient:
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.close()


class AsyncSorsaClient:
    """Asynchronous API client."""

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
    ) -> None:
        self._transport = AsyncTransport(api_key=api_key, base_url=base_url, timeout=timeout)
        self.users = AsyncUsersEndpoint(self._transport)
        self.tweets = AsyncTweetsEndpoint(self._transport)
        self.search = AsyncSearchEndpoint(self._transport)
        self.community = AsyncCommunityEndpoint(self._transport)
        self.verification = AsyncVerificationEndpoint(self._transport)
        self.score = AsyncScoreEndpoint(self._transport)
        self.lists = AsyncListsEndpoint(self._transport)
        self.technical = AsyncTechnicalEndpoint(self._transport)

    async def aclose(self) -> None:
        """Close underlying transport resources."""
        await self._transport.aclose()

    async def __aenter__(self) -> AsyncSorsaClient:
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        await self.aclose()

