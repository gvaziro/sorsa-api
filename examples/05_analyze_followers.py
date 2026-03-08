"""Print follower composition analytics for an account."""

from sorsa_api import SorsaClient, SorsaError

API_KEY = "YOUR_API_KEY"
USERNAME = "elonmusk"


def main() -> None:
    try:
        with SorsaClient(API_KEY) as client:
            stats = client.score.get_followers_stats(username=USERNAME)
            print(f"Followers count: {stats.followers_count}")
            print(f"Influencers count: {stats.influencers_count}")
            print(f"Projects count: {stats.projects_count}")
            print(f"Venture capitals count: {stats.venture_capitals_count}")
    except SorsaError as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
