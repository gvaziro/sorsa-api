"""Pydantic models for Sorsa API responses."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class SorsaBaseModel(BaseModel):
    """Base model with relaxed parsing and alias support."""

    model_config = ConfigDict(populate_by_name=True, extra="allow")


class UserRef(SorsaBaseModel):
    """Compact user representation used in nested payloads."""

    id: str | None = None
    username: str | None = None
    display_name: str | None = None


class User(SorsaBaseModel):
    """Public user profile object."""

    id: str | None = None
    username: str | None = None
    display_name: str | None = None
    description: str | None = None
    location: str | None = None
    followers_count: int | None = None
    followings_count: int | None = None
    tweets_count: int | None = None
    favourites_count: int | None = None
    media_count: int | None = None
    created_at: str | None = None
    profile_image_url: str | None = None
    profile_background_image_url: str | None = None
    bio_urls: list[str] = Field(default_factory=list)
    pinned_tweet_ids: list[str] = Field(default_factory=list)
    verified: bool | None = None
    protected: bool | None = None
    possibly_sensitive: bool | None = None
    can_dm: bool | None = None


class Follower(User):
    """Follower object including follow date."""

    follower_date: str | None = Field(default=None, alias="followerDate")


class TweetEntity(SorsaBaseModel):
    """Tweet entity object."""

    type: str | None = None
    link: str | None = None
    preview: str | None = None


class Tweet(SorsaBaseModel):
    """Main tweet object."""

    id: str | None = None
    full_text: str | None = None
    created_at: str | None = None
    conversation_id_str: str | None = None
    lang: str | None = None
    bookmark_count: int | None = None
    likes_count: int | None = None
    quote_count: int | None = None
    reply_count: int | None = None
    retweet_count: int | None = None
    view_count: int | None = None
    is_reply: bool | None = None
    is_quote_status: bool | None = None
    is_replies_limited: bool | None = None
    in_reply_to_tweet_id: str | None = None
    in_reply_to_username: str | None = None
    entities: list[TweetEntity] = Field(default_factory=list)
    user: UserRef | None = None
    quoted_status: Tweet | None = None
    retweeted_status: Tweet | None = None


class Article(SorsaBaseModel):
    """Article object returned by /article endpoint."""

    author: UserRef | None = None
    full_text: str | None = None
    preview_text: str | None = None
    published_at: str | None = None
    cover_image_url: str | None = None
    bookmark_count: int | None = None
    favorite_count: int | None = None
    quote_count: int | None = None
    reply_count: int | None = None
    retweet_count: int | None = None
    views: int | None = None


class AboutInfo(SorsaBaseModel):
    """About section metadata."""

    country: str | None = None
    username_change_count: int | None = None
    last_username_change_at: str | None = None


class Score(SorsaBaseModel):
    """Sorsa score response."""

    score: float | None = None


class ScoreChanges(SorsaBaseModel):
    """Score delta response."""

    week_delta: float | int | None = None
    month_delta: float | int | None = None


class FollowersStats(SorsaBaseModel):
    """Follower composition statistics."""

    followers_count: int | None = None
    influencers_count: int | None = None
    projects_count: int | None = None
    venture_capitals_count: int | None = None
    user_protected: bool | None = None


class FollowCheck(SorsaBaseModel):
    """Follow status check response."""

    follow: bool | None = None
    user_protected: bool | None = None


class CommentCheck(SorsaBaseModel):
    """Comment status check response."""

    commented: bool | None = None
    tweet: Tweet | None = None


class QuoteCheck(SorsaBaseModel):
    """Quoted/retweeted status check response."""

    status: str | None = None
    date: str | None = None
    text: str | None = None
    user_protected: bool | None = None


class RetweetCheck(SorsaBaseModel):
    """Retweet status check response."""

    retweet: bool | None = None
    user_protected: bool | None = None
    next_cursor: str | None = None


class CommunityMemberCheck(SorsaBaseModel):
    """Community membership check response."""

    is_member: bool | None = None


class KeyUsageInfo(SorsaBaseModel):
    """Usage info for current API key."""

    key_requests: int | None = None
    remaining_requests: int | None = None
    total_requests: int | None = None
    valid_until: str | None = None


class UsersResponse(SorsaBaseModel):
    """Users response wrapper."""

    users: list[User] = Field(default_factory=list)
    next_cursor: str | None = None
    cursor: str | None = None


class FollowersResponse(SorsaBaseModel):
    """Followers response wrapper."""

    users: list[Follower] = Field(default_factory=list)
    next_cursor: str | None = None
    cursor: str | None = None


class TweetsResponse(SorsaBaseModel):
    """Tweets response wrapper."""

    tweets: list[Tweet] = Field(default_factory=list)
    next_cursor: str | None = None
    cursor: str | None = None


class TweetsBulkResponse(SorsaBaseModel):
    """Bulk tweets response wrapper."""

    tweets: list[Tweet] = Field(default_factory=list)


class IdResponse(SorsaBaseModel):
    """Simple id response."""

    id: str | None = None


class HandleResponse(SorsaBaseModel):
    """Simple handle response."""

    handle: str | None = None

