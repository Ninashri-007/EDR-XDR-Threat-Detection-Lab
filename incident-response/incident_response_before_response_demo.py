import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

LOG_FILE = Path.home() / "edr-xdr-project" / "incident-response" / "incident_log.jsonl"


def record_incident(signature, source_ip, destination_ip, destination_port):
    incident = {
        "incident_id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "severity": "Medium",

        "signature": signature,
        "source_ip": source_ip,
        "destination_ip": destination_ip,
        "destination_port": destination_port,
        "action": "Logged for investigation",
        "status": "Recorded"
    }

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(incident) + "\n")

    print("Incident recorded successfully.")
    print(json.dumps(incident, indent=2))


if __name__ == "__main__":
    record_incident(
        signature="LAB TEST - Custom HTTP Detection",
        source_ip="10.10.10.5",
        destination_ip="10.10.10.4",
        destination_port=8000
    )
