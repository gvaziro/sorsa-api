"""Compare two accounts side-by-side."""

from sorsa_api import SorsaClient, SorsaError

API_KEY = "YOUR_API_KEY"
FIRST_USERNAME = "elonmusk"
SECOND_USERNAME = "naval"


def print_row(name: str, left: str | int | float | None, right: str | int | float | None) -> None:
    print(f"{name:<20} | {str(left):<15} | {str(right):<15}")


def main() -> None:
    try:
        with SorsaClient(API_KEY) as client:
            first_user = client.users.get_info(username=FIRST_USERNAME)
            second_user = client.users.get_info(username=SECOND_USERNAME)
            first_score = client.score.get_score(username=FIRST_USERNAME).score
            second_score = client.score.get_score(username=SECOND_USERNAME).score

            print(f"Comparing @{FIRST_USERNAME} vs @{SECOND_USERNAME}")
            print("-" * 56)
            print_row("Metric", FIRST_USERNAME, SECOND_USERNAME)
            print("-" * 56)
            print_row("Followers", first_user.followers_count, second_user.followers_count)
            print_row("Following", first_user.followings_count, second_user.followings_count)
            print_row("Tweets", first_user.tweets_count, second_user.tweets_count)
            print_row("Score", first_score, second_score)
    except SorsaError as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
