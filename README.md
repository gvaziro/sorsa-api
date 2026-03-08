# Sorsa API Python SDK

[![PyPI version](https://img.shields.io/pypi/v/sorsa-api.svg)](https://pypi.org/project/sorsa-api/)
[![Python versions](https://img.shields.io/pypi/pyversions/sorsa-api.svg)](https://pypi.org/project/sorsa-api/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Official Python SDK for the [Sorsa API](https://sorsa.io) with synchronous and asynchronous clients, typed models, and practical examples.

## Features

- Sync and async clients (`SorsaClient`, `AsyncSorsaClient`)
- Typed response models powered by Pydantic v2
- Endpoint groups for all API categories
- Optional auto-pagination for list endpoints
- Custom exception hierarchy for robust error handling
- 10 ready-to-run scripts in `examples/`

## Installation

```bash
pip install sorsa-api
```

## Quick Start

```python
from sorsa_api import SorsaClient

with SorsaClient("YOUR_API_KEY") as client:
    user = client.users.get_info(username="elonmusk")
    print(user.display_name, user.followers_count)
```

## Async Usage

```python
import asyncio
from sorsa_api import AsyncSorsaClient


async def main() -> None:
    async with AsyncSorsaClient("YOUR_API_KEY") as client:
        user = await client.users.get_info(username="elonmusk")
        print(user.display_name, user.followers_count)


asyncio.run(main())
```

## Pagination

You can fetch paginated endpoints in one call by enabling `auto_paginate=True`.

```python
from sorsa_api import SorsaClient

with SorsaClient("YOUR_API_KEY") as client:
    tweets = client.tweets.get_user_tweets(
        link="https://twitter.com/elonmusk",
        auto_paginate=True,
        limit=100,
    )
    print(len(tweets))
```

## Error Handling

```python
from sorsa_api import SorsaAuthError, SorsaClient, SorsaError

try:
    with SorsaClient("YOUR_API_KEY") as client:
        client.technical.key_usage_info()
except SorsaAuthError:
    print("Invalid API key")
except SorsaError as exc:
    print(f"API request failed: {exc}")
```

## Endpoint Reference

### Users

- `users.get_about(user_link|username|user_id)`
- `users.get_info(user_link|username|user_id)`
- `users.get_info_batch(usernames|user_ids)`
- `users.get_followers(..., auto_paginate=False, limit=None)`
- `users.get_follows(..., auto_paginate=False, limit=None)`
- `users.get_verified_followers(..., auto_paginate=False, limit=None)`

### Tweets

- `tweets.get_tweet_info(tweet_link)`
- `tweets.get_tweet_info_bulk(tweet_links)`
- `tweets.get_user_tweets(..., auto_paginate=False, limit=None)`
- `tweets.get_comments(tweet_link, ..., auto_paginate=False, limit=None)`
- `tweets.get_quotes(tweet_link, ..., auto_paginate=False, limit=None)`
- `tweets.get_retweets(tweet_link, ..., auto_paginate=False, limit=None)`
- `tweets.get_article(tweet_link)`

### Search

- `search.search_tweets(query, order=None, next_cursor=None)`
- `search.mentions(query, ..., next_cursor=None)`
- `search.search_users(query, next_cursor=None)`

### Community

- `community.get_members(community_link, ..., auto_paginate=False, limit=None)`
- `community.get_tweets(community_id, ..., auto_paginate=False, limit=None)`
- `community.search_tweets(community_link, query, ..., auto_paginate=False, limit=None)`

### Verification

- `verification.check_comment(tweet_link, user_handle=None, user_id=None)`
- `verification.check_follow(project_handle|project_id, user_link|username|user_id)`
- `verification.check_quoted(tweet_link, user_link|username|user_id)`
- `verification.check_retweet(tweet_link, user_link|username|user_id, next_cursor=None)`
- `verification.check_community_member(community_id, user_link|username|user_id)`

### Score and Analytics

- `score.get_score(link|username|user_id)`
- `score.get_score_changes(user_link|username|user_id)`
- `score.get_followers_stats(user_link|username|user_id)`
- `score.get_new_followers_7d(..., auto_paginate=False, limit=None)`
- `score.get_new_following_7d(..., auto_paginate=False, limit=None)`
- `score.get_top_followers(user_link|username|user_id)`
- `score.get_top_following(user_link|username|user_id)`

### Lists

- `lists.get_members(list_id)`
- `lists.get_followers(list_link, ..., auto_paginate=False, limit=None)`
- `lists.get_tweets(list_id, ..., auto_paginate=False, limit=None)`

### Technical

- `technical.username_to_id(user_handle)`
- `technical.id_to_username(user_id)`
- `technical.link_to_id(link)`
- `technical.key_usage_info()`

## Examples

See the `examples/` folder for complete scripts:

- `01_get_user_profile.py`
- `02_get_user_tweets.py`
- `03_search_tweets.py`
- `04_check_follow_status.py`
- `05_analyze_followers.py`
- `06_export_community_members.py`
- `07_monitor_mentions.py`
- `08_compare_accounts.py`
- `09_find_top_followers.py`
- `10_track_score_changes.py`

## Development

```bash
python -m pip install -e .
```

## Links

- Product: [sorsa.io](https://sorsa.io)
- API base URL: `https://api.sorsa.io/v3`
- API schema helper in this repository: `sorsa_api_llm_docs.md`

## License

MIT License. See [LICENSE](LICENSE).
