"""Search tweets with advanced query syntax."""

from sorsa_api import SorsaClient, SorsaError

API_KEY = "YOUR_API_KEY"
QUERY = "from:elonmusk since:2026-01-01 until:2026-01-31"
ORDER = "latest"


def main() -> None:
    try:
        with SorsaClient(API_KEY) as client:
            result = client.search.search_tweets(query=QUERY, order=ORDER)
            print(f"Tweets found: {len(result.tweets)}")
            for tweet in result.tweets[:10]:
                text = (tweet.full_text or "").replace("\n", " ").strip()
                print(f"- @{tweet.user.username if tweet.user else 'unknown'}: {text[:120]}")
    except SorsaError as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
