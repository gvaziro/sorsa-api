#!/usr/bin/env python3
"""
Скрипт проверки всех эндпоинтов Sorsa.io API v3.
Ключ берётся из .env (Sorsa_API_KEY).
"""

import os
import sys
from dataclasses import dataclass
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.sorsa.io/v3"
API_KEY = os.getenv("Sorsa_API_KEY")

# Тестовые данные для запросов
TEST_USERNAME = "elonmusk"
TEST_USER_ID = "44196397"
TEST_USER_LINK = "https://twitter.com/elonmusk"
TEST_TWEET_LINK = "https://twitter.com/elonmusk/status/123456789"
TEST_PROJECT_HANDLE = "tweetscout_io"
TEST_PROJECT_ID = "940691529697554432"
TEST_COMMUNITY_ID = "1966045657589813686"
TEST_COMMUNITY_LINK = "https://x.com/i/communities/1966045657589813686"
TEST_LIST_ID = "123456"
TEST_LIST_LINK = "https://twitter.com/i/lists/123456"


@dataclass
class EndpointResult:
    """Результат проверки эндпоинта."""
    name: str
    method: str
    path: str
    status: int
    ok: bool
    error: str | None = None
    response_preview: str | None = None


def get_headers() -> dict[str, str]:
    """Заголовки с API ключом."""
    return {"ApiKey": API_KEY or "", "Content-Type": "application/json"}


def check_response(response: requests.Response, max_preview: int = 100) -> str | None:
    """Краткий превью ответа."""
    try:
        text = response.text
        if len(text) > max_preview:
            return text[:max_preview] + "..."
        return text or None
    except Exception:
        return None


REQUEST_TIMEOUT = 15


def run_get(path: str, params: dict[str, Any] | None = None) -> EndpointResult:
    """GET запрос."""
    url = f"{BASE_URL}{path}"
    name = f"GET {path}"
    try:
        r = requests.get(url, headers=get_headers(), params=params or {}, timeout=REQUEST_TIMEOUT)
        r.raise_for_status()
        return EndpointResult(
            name=name,
            method="GET",
            path=path,
            status=r.status_code,
            ok=True,
            response_preview=check_response(r),
        )
    except requests.RequestException as e:
        status = getattr(e.response, "status_code", 0) if e.response else 0
        return EndpointResult(
            name=name,
            method="GET",
            path=path,
            status=status or -1,
            ok=False,
            error=str(e),
            response_preview=check_response(e.response) if e.response else None,
        )


def run_post(path: str, json_body: dict[str, Any]) -> EndpointResult:
    """POST запрос."""
    url = f"{BASE_URL}{path}"
    name = f"POST {path}"
    try:
        r = requests.post(url, headers=get_headers(), json=json_body, timeout=REQUEST_TIMEOUT)
        r.raise_for_status()
        return EndpointResult(
            name=name,
            method="POST",
            path=path,
            status=r.status_code,
            ok=True,
            response_preview=check_response(r),
        )
    except requests.RequestException as e:
        status = getattr(e.response, "status_code", 0) if e.response else 0
        return EndpointResult(
            name=name,
            method="POST",
            path=path,
            status=status or -1,
            ok=False,
            error=str(e),
            response_preview=check_response(e.response) if e.response else None,
        )


def run_all_checks() -> list[EndpointResult]:
    """Запуск проверки всех эндпоинтов."""
    results: list[EndpointResult] = []

    # --- Users Data ---
    results.append(run_get("/about", {"username": TEST_USERNAME}))
    results.append(run_get("/info", {"username": TEST_USERNAME}))
    results.append(run_get("/info-batch", {"usernames": [TEST_USERNAME]}))
    results.append(run_get("/followers", {"username": TEST_USERNAME}))
    results.append(run_get("/follows", {"username": TEST_USERNAME}))
    results.append(run_get("/verified-followers", {"username": TEST_USERNAME}))

    # --- Tweets ---
    results.append(run_post("/tweet-info", {"tweet_link": TEST_TWEET_LINK}))
    results.append(run_post("/tweet-info-bulk", {"tweet_links": [TEST_TWEET_LINK]}))
    results.append(run_post("/user-tweets", {"link": TEST_USER_LINK}))
    results.append(run_post("/comments", {"tweet_link": TEST_TWEET_LINK}))
    results.append(run_post("/quotes", {"tweet_link": TEST_TWEET_LINK}))
    results.append(run_post("/retweets", {"tweet_link": TEST_TWEET_LINK}))
    results.append(run_post("/article", {"tweet_link": "https://x.com/i/article/123"}))

    # --- Search ---
    results.append(run_post("/search-tweets", {"query": "from:elonmusk", "order": "latest"}))
    results.append(run_post("/mentions", {"query": TEST_USERNAME}))
    results.append(run_post("/search-users", {"query": TEST_USERNAME}))

    # --- Community ---
    results.append(run_post("/community-members", {"community_link": TEST_COMMUNITY_ID}))
    results.append(run_post("/community-tweets", {"community_id": TEST_COMMUNITY_ID}))
    results.append(run_post("/community-search-tweets", {
        "community_link": TEST_COMMUNITY_LINK,
        "query": TEST_USERNAME,
    }))

    # --- Verification ---
    results.append(run_get("/check-comment", {
        "tweet_link": TEST_TWEET_LINK,
        "user_handle": TEST_USERNAME,
    }))
    results.append(run_post("/check-follow", {
        "project_handle": TEST_PROJECT_HANDLE,
        "username": TEST_USERNAME,
    }))
    results.append(run_post("/check-quoted", {
        "tweet_link": TEST_TWEET_LINK,
        "username": TEST_USERNAME,
    }))
    results.append(run_post("/check-retweet", {
        "tweet_link": TEST_TWEET_LINK,
        "username": TEST_USERNAME,
    }))
    results.append(run_post("/check-community-member", {
        "community_id": TEST_COMMUNITY_ID,
        "username": TEST_USERNAME,
    }))

    # --- Sorsa Info Crypto ---
    results.append(run_get("/score", {"username": TEST_USERNAME}))
    results.append(run_get("/score-changes", {"username": TEST_USERNAME}))
    results.append(run_get("/followers-stats", {"username": TEST_USERNAME}))
    results.append(run_get("/new-followers-7d", {"username": TEST_USERNAME}))
    results.append(run_get("/new-following-7d", {"username": TEST_USERNAME}))
    results.append(run_get("/top-followers", {"username": TEST_USERNAME}))
    results.append(run_get("/top-following", {"username": TEST_USERNAME}))

    # --- Technical ---
    results.append(run_get(f"/username-to-id/{TEST_USERNAME}"))
    results.append(run_get(f"/id-to-username/{TEST_USER_ID}"))
    results.append(run_get("/link-to-id", {"link": TEST_USER_LINK}))
    results.append(run_get("/key-usage-info"))

    # --- Lists ---
    results.append(run_get("/list-members", {"list_id": TEST_LIST_ID}))
    results.append(run_get("/list-followers", {"list_link": TEST_LIST_LINK}))
    results.append(run_get("/list-tweets", {"list_id": TEST_LIST_ID}))

    return results


def main() -> None:
    if not API_KEY:
        print("Ошибка: Sorsa_API_KEY не найден в .env")
        sys.exit(1)

    print("=" * 60)
    print("Проверка эндпоинтов Sorsa.io API v3")
    print("=" * 60)

    results = run_all_checks()
    ok_count = sum(1 for r in results if r.ok)
    fail_count = len(results) - ok_count

    for r in results:
        icon = "✓" if r.ok else "✗"
        status_str = f"[{r.status}]" if r.status > 0 else "[err]"
        print(f"\n{icon} {r.name} {status_str}")
        if r.error:
            print(f"   Ошибка: {r.error}")
        if r.response_preview and not r.ok:
            print(f"   Ответ: {r.response_preview[:80]}...")

    print("\n" + "=" * 60)
    print(f"Итого: {ok_count} успешно, {fail_count} с ошибками из {len(results)}")
    print("=" * 60)

    sys.exit(1 if fail_count > 0 else 0)


if __name__ == "__main__":
    main()
