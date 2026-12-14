import json
import ipaddress
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path.home() / "edr-xdr-project"

FEED_FILE = BASE_DIR / "threat-intelligence" / "ioc_feed.json"
INCIDENT_FILE = BASE_DIR / "incident-response" / "incident_log.jsonl"
OUTPUT_FILE = BASE_DIR / "threat-intelligence" / "enriched_incidents.jsonl"


def enrich_incident(incident):
    source_ip = str(ipaddress.ip_address(incident["source_ip"]))

    with FEED_FILE.open(encoding="utf-8") as file:
        feed = json.load(file)

    matches = [
        indicator
        for indicator in feed["indicators"]
        if indicator["indicator"] == source_ip
    ]

    enriched = {
        "enriched_at": datetime.now(timezone.utc).isoformat(),
        "incident": incident,
        "threat_intelligence": {
            "feed_name": feed["feed_name"],
            "match_found": bool(matches),
            "matches": matches
        }
    }

    with OUTPUT_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(enriched) + "\n")

    print(json.dumps(enriched, indent=2))


if __name__ == "__main__":
    source_ip = input("Enter the incident source IP to enrich: ").strip()

    try:
        source_ip = str(ipaddress.ip_address(source_ip))

        with INCIDENT_FILE.open(encoding="utf-8") as file:
            incidents = [
                json.loads(line) for line in file if line.strip()
            ]

        incident = next(
            (
                item for item in reversed(incidents)
                if item.get("source_ip") == source_ip
            ),
            None
        )

        if incident is None:
            print("No recorded incident found for that source IP.")
        else:
            enrich_incident(incident)

    except ValueError:
        print("Invalid IP address.")

    except FileNotFoundError as error:
        print(f"Required file not found: {error.filename}")
