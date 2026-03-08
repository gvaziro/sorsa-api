"""Monitor recent mentions for a specific account handle."""

from sorsa_api import SorsaClient, SorsaError

API_KEY = "YOUR_API_KEY"
QUERY = "elonmusk"
MIN_LIKES = 50
MIN_REPLIES = 10
MIN_RETWEETS = 20


def main() -> None:
    try:
        with SorsaClient(API_KEY) as client:
            result = client.search.mentions(
                query=QUERY,
                order="latest",
                min_likes=MIN_LIKES,
                min_replies=MIN_REPLIES,
                min_retweets=MIN_RETWEETS,
            )
            print(f"Mentions found: {len(result.tweets)}")
            for tweet in result.tweets[:20]:
                user = tweet.user.username if tweet.user else "unknown"
                text = (tweet.full_text or "").replace("\n", " ").strip()
                print(f"@{user}: {text[:120]}")
    except SorsaError as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
