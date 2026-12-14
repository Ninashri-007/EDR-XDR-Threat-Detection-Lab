import json
import ipaddress
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path.home() / "edr-xdr-project" / "threat-intelligence"

FEED_FILE = BASE_DIR / "ioc_feed.json"
RESULT_FILE = BASE_DIR / "lookup_results.jsonl"


def lookup_ip(ip_address):
    ip_address = str(ipaddress.ip_address(ip_address))

    with FEED_FILE.open(encoding="utf-8") as file:
        feed = json.load(file)

    matches = [
        indicator
        for indicator in feed["indicators"]
        if indicator["type"] == "ipv4"
        and indicator["indicator"] == ip_address
    ]

    result = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "indicator_checked": ip_address,
        "match_found": bool(matches),
        "feed_name": feed["feed_name"],
        "matches": matches
    }

    with RESULT_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(result) + "\n")

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    test_ip = input("Enter an IP address to check: ").strip()

    try:
        lookup_ip(test_ip)
    except ValueError:
        print("Invalid IP address. Please enter a valid IPv4 or IPv6 address.")

