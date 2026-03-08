"""Check whether one account follows another."""

from sorsa_api import SorsaClient, SorsaError

API_KEY = "YOUR_API_KEY"
PROJECT_HANDLE = "tweetscout_io"
USERNAME = "elonmusk"


def main() -> None:
    try:
        with SorsaClient(API_KEY) as client:
            result = client.verification.check_follow(project_handle=PROJECT_HANDLE, username=USERNAME)
            print(f"User: {USERNAME}")
            print(f"Target account: {PROJECT_HANDLE}")
            print(f"Follows target: {result.follow}")
            print(f"User protected: {result.user_protected}")
    except SorsaError as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
