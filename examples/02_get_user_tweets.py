"""Fetch and print latest tweets from a user."""

from sorsa_api import SorsaClient, SorsaError

API_KEY = "YOUR_API_KEY"
USER_LINK = "https://twitter.com/elonmusk"
MAX_TWEETS = 20


def main() -> None:
    try:
        with SorsaClient(API_KEY) as client:
            tweets = client.tweets.get_user_tweets(link=USER_LINK, auto_paginate=True, limit=MAX_TWEETS)
            print(f"Fetched {len(tweets)} tweets")
            for index, tweet in enumerate(tweets, start=1):
                text = (tweet.full_text or "").replace("\n", " ").strip()
                print(f"{index}. {text[:140]}")
    except SorsaError as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
