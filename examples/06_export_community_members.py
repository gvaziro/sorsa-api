"""Export community members to CSV."""

import csv

from sorsa_api import SorsaClient, SorsaError

API_KEY = "YOUR_API_KEY"
COMMUNITY_LINK = "https://x.com/i/communities/1966045657589813686"
OUTPUT_FILE = "community_members.csv"
MAX_MEMBERS = 500


def main() -> None:
    try:
        with SorsaClient(API_KEY) as client:
            users = client.community.get_members(
                community_link=COMMUNITY_LINK,
                auto_paginate=True,
                limit=MAX_MEMBERS,
            )
            with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csv_file:
                writer = csv.DictWriter(csv_file, fieldnames=["id", "username", "display_name", "followers_count"])
                writer.writeheader()
                for user in users:
                    writer.writerow(
                        {
                            "id": user.id,
                            "username": user.username,
                            "display_name": user.display_name,
                            "followers_count": user.followers_count,
                        }
                    )
            print(f"Exported {len(users)} members to {OUTPUT_FILE}")
    except SorsaError as exc:
        print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()
