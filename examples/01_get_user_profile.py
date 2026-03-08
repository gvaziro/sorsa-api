"""Fetch and print a public user profile."""

from sorsa_api import SorsaClient, SorsaError

API_KEY = "YOUR_API_KEY"
USERNAME = "elonmusk"


def main() -> None:
    try:
        with SorsaClient(API_KEY) as client:
            user = client.users.get_info(username=USERNAME)
            print(f"Username: {user.username}")
            print(f"Display name: {user.display_name}")
            print(f"Followers: {user.followers_count}")
            print(f"Following: {user.followings_count}")
            print(f"Tweets: {user.tweets_count}")
            print(f"Verified: {user.verified}")
    except SorsaError as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
