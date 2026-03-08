"""List top followers ranked by Sorsa score."""

from sorsa_api import SorsaClient, SorsaError

API_KEY = "YOUR_API_KEY"
USERNAME = "elonmusk"


def main() -> None:
    try:
        with SorsaClient(API_KEY) as client:
            top = client.score.get_top_followers(username=USERNAME)
            print(f"Top followers for @{USERNAME}:")
            for index, user in enumerate(top.users, start=1):
                print(f"{index:>2}. @{user.username} ({user.display_name})")
    except SorsaError as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
