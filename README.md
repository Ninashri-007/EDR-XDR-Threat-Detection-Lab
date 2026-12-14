# EDR and XDR: Multi-Source Threat Detection and Response Lab

A student cybersecurity project demonstrating selected Endpoint Detection and Response (EDR) and Extended Detection and Response (XDR) concepts in an isolated virtual lab.

## Project overview

This project combines endpoint telemetry, network threat detection, centralized security monitoring, file-integrity monitoring, basic threat-intelligence enrichment, and a simulated incident-response workflow.

The lab uses Sysmon to collect Windows endpoint events, Suricata to inspect network traffic, and Wazuh to centralize monitoring and generate alerts. Python scripts demonstrate IOC lookup, incident enrichment, and response logging.

> **Scope note:** This is an academic lab demonstrating selected EDR/XDR capabilities. It is not a complete commercial XDR platform. Cross-source correlation is manual, the IOC feed is simulated, and the response action is simulated rather than actually blocking an IP address.

## Lab architecture

| Component | Role |
|---|---|
| VirtualBox | Hosts the isolated virtual machines |
| Windows endpoint | Generates endpoint activity for monitoring |
| Sysmon | Collects Windows process and network telemetry |
| Wazuh | Centralizes agent data, monitoring, and alerting |
| Ubuntu Server | Runs Suricata, a Wazuh agent, and project scripts |
| Suricata | Detects selected network activity using rules |
| Kali Linux | Separate security-testing environment |
| Python | Performs IOC lookup, enrichment, and response simulation |
| MITRE ATT&CK | Provides a framework for describing relevant adversary techniques |

## Implemented features

- Windows endpoint monitoring through Sysmon.
- Centralized security monitoring through Wazuh.
- A custom Wazuh rule for repeated failed-login activity.
- File Integrity Monitoring (FIM) on a monitored Windows directory.
- Network detection using Suricata and a custom HTTP GET test rule.
- Manual comparison of endpoint and network events for investigation.
- IOC lookup against a simulated JSON feed.
- Incident enrichment and JSONL record generation.
- Simulated incident-response recommendation with an audit log.
- An investigation timeline exported as CSV.

## Detection rules

### Suricata custom HTTP test rule

The lab includes a custom rule that alerts on an established HTTP request using the GET method:

```text
alert http any any -> any any (msg:"LAB TEST - Custom HTTP Detection"; flow:established,to_server; http.method; content:"GET"; sid:1000001; rev:1;)
```

Custom Suricata signature ID: `1000001`.

### Wazuh failed-login rule

A custom Wazuh rule was used to detect repeated failed-login activity. The rule is identified as `100502` and is mapped to MITRE ATT&CK technique `T1110` (Brute Force).

## Evaluation results

### File Integrity Monitoring

Eight FIM detection-latency trials were recorded.

| Metric | Result |
|---|---:|
| Trials | 8 |
| Successful detections | 8 |
| Mean latency | 5.356 seconds |
| Median latency | 5.543 seconds |
| Minimum latency | 4.879 seconds |
| Maximum latency | 5.706 seconds |

These values describe the observed results in this lab environment; they are not a general performance guarantee.

### Network detection

A controlled HTTP GET test was detected by Suricata using the custom signature `1000001`. The corresponding Suricata alert was also visible through Wazuh under alert rule `86601`.

### Cross-source investigation

Windows Sysmon network telemetry and the Suricata network alert were compared manually using available event details such as IP addresses, ports, protocol, and timestamps. This demonstrates an investigation workflow, not automated cross-source correlation.

## IOC enrichment and response simulation

The project uses a simulated IOC feed stored in JSON. A Python lookup script checks an indicator against that feed, and enrichment output is written as JSONL records.

The sample indicator `198.51.100.23` belongs to a documentation/test IP range. It is used as a lab example and must not be described as a confirmed malicious public IP.

The incident-response script records a recommended action and an audit entry. It does **not** apply a firewall rule, block an IP, isolate an endpoint, or make network changes.

## Repository structure

```text
EDR-XDR-Threat-Detection-Lab/
├── README.md
├── architecture/
│   └── architecture-diagram.png
├── detection-rules/
│   ├── wazuh_rules.xml
│   └── suricata_rules.rules
├── docs/
│   ├── testing-results.md
│   └── limitations.md
├── incident-response/
│   ├── incident_response.py
│   └── incident_log_sample.jsonl
├── reports/
│   └── project-report.pdf
├── screenshots/
│   └── (project evidence screenshots)
└── threat-intelligence/
    ├── ioc_feed.json
    ├── ioc_lookup.py
    └── enrich_incident.py
```

Only add files that have actually been created and reviewed. The structure above is a suggested organization for the repository.

## Safety and privacy before publishing

Before making this repository public:

- Remove passwords, tokens, API keys, private keys, and credentials.
- Review screenshots for usernames, email addresses, hostnames, public IP addresses, browser tabs, and other personal information.
- Do not upload virtual-machine disk files such as `.vdi` or `.vmdk`.
- Do not upload full raw logs unless they have been reviewed and sanitized.
- Keep only representative screenshots and sample logs needed to explain the project.
- Check configuration files for secrets and environment-specific information.

## Disclaimer

This project was created for educational and controlled-lab purposes. Run tests only on systems and networks you own or are explicitly authorized to assess.
