import json
import ipaddress
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent

FEED_FILE = BASE_DIR / "ioc_feed.json"
RESULT_FILE = BASE_DIR / "lookup_results.jsonl"


def is_valid_ip(ip):
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False


def load_ioc_feed():
    with open(FEED_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def lookup_ioc(ip):
    if not is_valid_ip(ip):
        return {
            "indicator": ip,
            "match_found": False,
            "message": "Invalid IP address"
        }

    feed = load_ioc_feed()
    match = None

    for indicator in feed.get("indicators", []):
        if (
            indicator.get("type") == "ip"
            and indicator.get("value") == ip
        ):
            match = indicator
            break

    result = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "feed_name": feed.get("feed_name"),
        "indicator": ip,
        "match_found": match is not None,
        "match_details": match
    }

    with open(RESULT_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(result) + "\n")

    return result


if __name__ == "__main__":
    target_ip = input("Enter an IP address to check: ")

    result = lookup_ioc(target_ip)

    print(json.dumps(result, indent=4))
