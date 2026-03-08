# Sorsa.io API v3

LLM-readable reference for the Sorsa.io API based on the provided OpenAPI 3.0.3 schema.

## Overview

- **Title:** API Sorsa.io
- **Version:** 3.0
- **Base URL:** `https://api.sorsa.io/v3`
- **Auth:** API key in header `ApiKey`
- **Format:** JSON request and response bodies

## Authentication

Send your API key in every request:

```http
ApiKey: YOUR_API_KEY
```

Example:

```bash
curl -H "ApiKey: YOUR_API_KEY" https://api.sorsa.io/v3/info?username=elonmusk
```

## Common rules

### User identifiers
Most user-related endpoints accept one of these inputs:

- `user_link`: full X/Twitter profile URL
- `username`: handle without assumptions about formatting
- `user_id`: numeric string user ID

### Pagination
Cursor-based endpoints return a cursor string when more data is available.

Common cursor fields:
- `next_cursor`
- `cursor`

### Standard error response

```json
{
  "message": "error description"
}
```

Typical error codes:
- `400` Bad Request
- `403` Forbidden
- `404` Not Found
- `500` Internal Server Error

---

# Data Models

## User
Basic public profile object.

```json
{
  "id": "44196397",
  "username": "elonmusk",
  "display_name": "Elon Musk",
  "description": "...",
  "location": "...",
  "followers_count": 100,
  "followings_count": 50,
  "tweets_count": 1000,
  "favourites_count": 200,
  "media_count": 30,
  "created_at": "2021-01-01T00:00:00Z",
  "profile_image_url": "...",
  "profile_background_image_url": "...",
  "bio_urls": ["..."],
  "pinned_tweet_ids": ["..."],
  "verified": true,
  "protected": false,
  "possibly_sensitive": false,
  "can_dm": true
}
```

## Follower
Same as `User`, plus:

```json
{
  "followerDate": "2026-01-01T00:00:00Z"
}
```

## TweetEntity

```json
{
  "type": "url",
  "link": "https://...",
  "preview": "preview text"
}
```

## Tweet
Main tweet object. Nested quoted and retweeted tweets may appear inside the same structure.

```json
{
  "id": "123",
  "full_text": "tweet text",
  "created_at": "2026-01-01T00:00:00Z",
  "conversation_id_str": "123",
  "lang": "en",
  "bookmark_count": 1,
  "likes_count": 10,
  "quote_count": 2,
  "reply_count": 3,
  "retweet_count": 4,
  "view_count": 100,
  "is_reply": false,
  "is_quote_status": false,
  "is_replies_limited": false,
  "in_reply_to_tweet_id": "",
  "in_reply_to_username": "",
  "entities": [],
  "user": { "id": "1", "username": "example" },
  "quoted_status": null,
  "retweeted_status": null
}
```

## Response wrappers

### UsersResponse

```json
{
  "next_cursor": "abc123",
  "users": [ { "id": "1", "username": "example" } ]
}
```

### FollowersResponse

```json
{
  "users": [ { "id": "1", "username": "example", "followerDate": "2026-01-01T00:00:00Z" } ]
}
```

### TweetsResponse

```json
{
  "next_cursor": "abc123",
  "tweets": [ { "id": "123", "full_text": "..." } ]
}
```

### TweetsBulkResponse

```json
{
  "tweets": [ { "id": "123", "full_text": "..." } ]
}
```

---

# Endpoint Reference

## Users Data

### GET `/about`
Returns data from the account About section.

**Purpose**
- Country
- Username change count
- Last username change date
- May also include affiliation and identity-related metadata when available

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string

**Response**

```json
{
  "country": "United States",
  "username_change_count": 1,
  "last_username_change_at": "2021-01-01T00:00:00Z"
}
```

### GET `/info`
Returns basic public profile data for one account.

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string

**Response**
- `User`

### GET `/info-batch`
Returns basic public profile data for multiple accounts.

**Query parameters**
- `usernames` string array
- `user_ids` string array

**Response**

```json
{
  "users": [ { "id": "1", "username": "example" } ]
}
```

### GET `/followers`
Returns followers of an account.

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string
- `cursor` integer

**Response**
- `UsersResponse`

### GET `/follows`
Returns accounts followed by a user.

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string
- `cursor` integer

**Response**
- `UsersResponse`

### GET `/verified-followers`
Returns verified followers of an account.

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string
- `cursor` string

**Response**
- `UsersResponse`

---

## Tweets

### POST `/tweet-info`
Returns full data for one tweet by tweet URL.

**Request body**

```json
{
  "tweet_link": "https://twitter.com/user/status/123"
}
```

**Response**
- `Tweet`

### POST `/tweet-info-bulk`
Returns full data for multiple tweets.

**Request body**

```json
{
  "tweet_links": [
    "https://twitter.com/user/status/123",
    "https://twitter.com/user/status/456"
  ]
}
```

**Response**
- `TweetsBulkResponse`

### POST `/user-tweets`
Returns tweets posted by a specific user.

**Request body**

```json
{
  "link": "https://twitter.com/username",
  "user_id": "123",
  "next_cursor": "ASDJKHFJWQE123Q"
}
```

**Notes**
- Supports either `link` or `user_id`
- Up to 20 tweets per request

**Response**
- `TweetsResponse`

### POST `/comments`
Returns replies under a tweet.

**Request body**

```json
{
  "tweet_link": "https://twitter.com/user/status/123",
  "next_cursor": "JKHSJFHADUYJKSDy2y3u123"
}
```

**Response**
- `TweetsResponse`

### POST `/quotes`
Returns quote tweets for a tweet.

**Request body**

```json
{
  "tweet_link": "https://twitter.com/user/status/123",
  "next_cursor": "JKHSJFHADUYJKSDy2y3u123"
}
```

**Response**
- `TweetsResponse`

### POST `/retweets`
Returns users who retweeted a tweet.

**Request body**

```json
{
  "tweet_link": "https://twitter.com/user/status/123",
  "next_cursor": "JKHSJFHADUYJKSDy2y3u123"
}
```

**Response**
- `UsersResponse`

### POST `/article`
Returns full data for a Twitter/X Article.

**Request body**

```json
{
  "tweet_link": "https://x.com/i/article/..."
}
```

**Response**

```json
{
  "author": { "id": "1", "username": "example" },
  "full_text": "...",
  "preview_text": "...",
  "published_at": "2026-01-01T00:00:00Z",
  "cover_image_url": "...",
  "bookmark_count": 1,
  "favorite_count": 10,
  "quote_count": 2,
  "reply_count": 3,
  "retweet_count": 4,
  "views": 100
}
```

---

## Search

### POST `/search-tweets`
Advanced tweet search. Syntax follows X/Twitter advanced search operators.

**Request body**

```json
{
  "query": "from:elonmusk since:2026-01-01 until:2026-01-31",
  "order": "popular",
  "next_cursor": "JKHSJFHADUYJKSDy2y3u123"
}
```

**Supported fields**
- `query` string
- `order` string, usually `popular` or `latest`
- `next_cursor` string

**Response**
- `TweetsResponse`

### POST `/mentions`
Searches tweets that mention a specific account, with optional filters.

**Request body**

```json
{
  "query": "elonmusk",
  "order": "popular",
  "min_likes": 100,
  "min_replies": 100,
  "min_retweets": 100,
  "since_date": "2026-01-01",
  "until_date": "2026-01-31",
  "next_cursor": "JKHSJFHADUYJKSDy2y3u123"
}
```

**Response**
- `TweetsResponse`

### POST `/search-users`
Searches users by keyword or phrase.

**Request body**

```json
{
  "query": "elonmusk",
  "next_cursor": "JKHSJFHADUYJKSDy2y3u123"
}
```

**Response**
- `UsersResponse`

---

## Community

### POST `/community-members`
Returns members of a Twitter/X Community.

**Request body**

```json
{
  "community_link": "1966045657589813686",
  "next_cursor": "123"
}
```

**Required**
- `community_link`

**Response**
- `UsersResponse`

### POST `/community-tweets`
Returns tweets from a Community.

**Request body**

```json
{
  "community_id": "1966045657589813686",
  "order_by": "popular",
  "next_cursor": "123"
}
```

**Required**
- `community_id`

**Response**
- `TweetsResponse`

### POST `/community-search-tweets`
Searches tweets inside a Community.

**Request body**

```json
{
  "community_link": "https://x.com/i/communities/1966045657589813686",
  "query": "elonmusk",
  "order_by": "popular",
  "next_cursor": "123"
}
```

**Required**
- `community_link`

**Response**
- `TweetsResponse`

---

## Verification

### GET `/check-comment`
Checks whether a user replied under a tweet.

**Query parameters**
- `tweet_link` string
- `user_handle` string
- `user_id` string

**Response**

```json
{
  "commented": true,
  "tweet": { "id": "123", "full_text": "reply text" }
}
```

### POST `/check-follow`
Checks whether one user follows another account.

**Request body**

```json
{
  "project_handle": "tweetscout_io",
  "project_id": "940691529697554432",
  "user_link": "https://twitter.com/elonmusk",
  "username": "elonmusk",
  "user_id": "44196397"
}
```

**Response**

```json
{
  "follow": true,
  "user_protected": false
}
```

### POST `/check-quoted`
Checks whether a user quoted or retweeted a tweet.

**Request body**

```json
{
  "tweet_link": "https://twitter.com/TweetScout_io/status/1782368585664626774",
  "user_link": "https://twitter.com/elonmusk",
  "username": "elonmusk",
  "user_id": "44196397"
}
```

**Response**

```json
{
  "status": "quoted",
  "date": "2024-04-27 06:43:09",
  "text": "Quote text",
  "user_protected": false
}
```

### POST `/check-retweet`
Checks whether a user retweeted a tweet.

**Request body**

```json
{
  "tweet_link": "https://twitter.com/user/status/123",
  "username": "elonmusk",
  "user_link": "https://twitter.com/elonmusk",
  "user_id": "44196397",
  "next_cursor": "abc123"
}
```

**Notes**
- Reviews up to 100 retweets per request
- Use `next_cursor` to continue if needed

**Response**

```json
{
  "retweet": true,
  "user_protected": false,
  "next_cursor": "abc123"
}
```

### POST `/check-community-member`
Checks whether a user belongs to a Community.

**Request body**

```json
{
  "community_id": "1966045657589813686",
  "user_link": "https://twitter.com/elonmusk",
  "username": "elonmusk",
  "user_id": "44196397"
}
```

**Response**

```json
{
  "is_member": true
}
```

---

## Sorsa Info Crypto Related

### GET `/score`
Returns Sorsa Score for an account.

**Query parameters**
- `link` string
- `username` string
- `user_id` string

**Response**

```json
{
  "score": 1.25
}
```

### GET `/score-changes`
Returns weekly and monthly score delta.

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string

**Response**

```json
{
  "week_delta": 12,
  "month_delta": 24
}
```

### GET `/followers-stats`
Returns follower composition statistics using Sorsa categories.

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string

**Response**

```json
{
  "followers_count": 16,
  "influencers_count": 12,
  "projects_count": 3,
  "venture_capitals_count": 1,
  "user_protected": false
}
```

### GET `/new-followers-7d`
Returns tracked accounts that started following the user during the last 7 days.

**Important**
Only accounts already present in the Sorsa database are returned.

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string

**Response**
- `FollowersResponse`

### GET `/new-following-7d`
Returns tracked accounts that the user started following during the last 7 days.

**Important**
Only accounts already present in the Sorsa database are returned.

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string

**Response**
- `FollowersResponse`

### GET `/top-followers`
Returns top 20 followers ranked by Sorsa Score.

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string

**Response**
- `FollowersResponse`

### GET `/top-following`
Returns top 20 followed accounts ranked by Sorsa Score.

**Query parameters**
- `user_link` string
- `username` string
- `user_id` string

**Response**
- `FollowersResponse`

---

## Technical Endpoints

### GET `/username-to-id/{user_handle}`
Converts username to user ID.

**Path parameters**
- `user_handle` string, required

**Response**

```json
{
  "id": "1"
}
```

### GET `/id-to-username/{user_id}`
Converts user ID to current username.

**Path parameters**
- `user_id` string, required

**Response**

```json
{
  "handle": "elonmusk"
}
```

### GET `/link-to-id`
Extracts user ID from profile URL.

**Query parameters**
- `link` string, required

**Response**

```json
{
  "id": "1"
}
```

### GET `/key-usage-info`
Returns usage info for the current API key.

**Response**

```json
{
  "key_requests": 100,
  "remaining_requests": 100,
  "total_requests": 1000,
  "valid_until": "2021-01-01T00:00:00Z"
}
```

---

## Lists

### GET `/list-members`
Returns members of a Twitter/X list.

**Query parameters**
- `list_id` string, required

**Response**
- `UsersResponse`

### GET `/list-followers`
Returns followers of a Twitter/X list.

**Query parameters**
- `list_link` string, required
- `next_cursor` string

**Response**
- `UsersResponse`

### GET `/list-tweets`
Returns tweets from accounts included in a Twitter/X list.

**Query parameters**
- `list_id` string, required
- `cursor` string

**Response**
- `TweetsResponse`

---

# Minimal request examples

## Get user profile

```bash
curl -X GET "https://api.sorsa.io/v3/info?username=elonmusk" \
  -H "ApiKey: YOUR_API_KEY"
```

## Get user tweets

```bash
curl -X POST "https://api.sorsa.io/v3/user-tweets" \
  -H "ApiKey: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "link": "https://twitter.com/elonmusk"
  }'
```

## Search tweets

```bash
curl -X POST "https://api.sorsa.io/v3/search-tweets" \
  -H "ApiKey: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "from:elonmusk since:2026-01-01 until:2026-01-31",
    "order": "latest"
  }'
```

## Check follow status

```bash
curl -X POST "https://api.sorsa.io/v3/check-follow" \
  -H "ApiKey: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "project_handle": "tweetscout_io",
    "username": "elonmusk"
  }'
```

---

# Notes for LLM usage

- Prefer stable identifiers when possible: `user_id` over `username`, and `tweet_link` over free-form tweet text.
- Treat `next_cursor` as opaque. Do not parse or modify it.
- `new-followers-7d` and `new-following-7d` are database-limited and do not represent the full X graph.
- `check-retweet` may require multiple paginated requests for certainty.
- Nested tweet objects can appear in `quoted_status` and `retweeted_status`.
- Some endpoints accept multiple alternative identifiers, but only one valid identifier is typically needed.

---

# Suggested canonical grouping for docs navigation

- Users Data
- Tweets
- Search
- Community
- Verification
- Sorsa Info Crypto Related
- Technical Endpoints
- Lists

