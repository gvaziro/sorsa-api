"""Track weekly and monthly score changes for one account."""

from sorsa_api import SorsaClient, SorsaError

API_KEY = "YOUR_API_KEY"
USERNAME = "elonmusk"


def main() -> None:
    try:
        with SorsaClient(API_KEY) as client:
            score = client.score.get_score(username=USERNAME)
            changes = client.score.get_score_changes(username=USERNAME)

            print(f"Account: @{USERNAME}")
            print(f"Current score: {score.score}")
            print(f"Weekly delta: {changes.week_delta}")
            print(f"Monthly delta: {changes.month_delta}")
    except SorsaError as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
