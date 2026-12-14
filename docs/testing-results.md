# Testing Results

This document records the main validation tests performed in the EDR/XDR security lab.

## 1. File Integrity Monitoring (FIM)

**Objective:** Verify that Wazuh detects changes inside the monitored Windows directory.

**Test directory:** `C:\WazuhLab\FIM-Test`

| Metric | Result |
|---|---:|
| Total trials | 8 |
| Successful detections | 8 |
| Mean detection latency | 5.356 seconds |
| Median detection latency | 5.543 seconds |
| Minimum latency | 4.879 seconds |
| Maximum latency | 5.706 seconds |

**Result:** All eight recorded trials generated detection events.

## 2. Failed Login Detection

**Objective:** Test the custom Wazuh rule for repeated failed-login activity.

- Custom Wazuh rule: `100502`
- Rule level: 10
- Detection frequency: 3 matching events within 120 seconds
- MITRE ATT&CK mapping: `T1110 – Brute Force`

**Result:** The repeated failed-login test using `WazuhLabInvalidUser` triggered the custom detection rule.

## 3. Network Detection with Suricata

**Objective:** Detect controlled HTTP GET traffic.

- Suricata custom signature: `1000001`
- Wazuh alert rule: `86601`
- Test destination: Ubuntu HTTP test server, port `8000`

**Result:** Suricata generated an alert for the custom HTTP detection rule, and the alert was visible in Wazuh.

## 4. Manual Cross-Source Investigation

**Objective:** Compare endpoint and network events.

**Sources:**
- Windows Sysmon Event ID 3.
- Suricata network alert.

**Comparison fields:** IP addresses, ports, protocol, and timestamps.

**Result:** The records were manually compared. Their timestamps were approximately 8.7 seconds apart.

**Note:** Automated cross-source correlation was not implemented.

## 5. IOC Lookup and Enrichment

**Objective:** Demonstrate indicator lookup using a simulated threat-intelligence feed.

**Implementation:**
- Simulated IOC dataset stored in JSON.
- Python-based indicator lookup.
- Enrichment records stored in JSONL.

**Result:** The test lookup returned `match_found: true`.

**Important:** The sample IP `198.51.100.23` belongs to a reserved documentation range. It is not a confirmed malicious public IP.

## 6. Incident Response Simulation

**Objective:** Record a recommended response action.

**Result:**

`Simulated response: IP block recommended`

Status:

`Simulation only; no network changes made`

The script records a recommendation but does not actually block IP addresses or modify firewall settings.

## Overall Evaluation

The lab demonstrated selected EDR/XDR capabilities through endpoint monitoring, network detection, centralized alerting, file-integrity monitoring, manual event investigation, IOC enrichment, and simulated incident-response logging.

These results apply to the controlled lab environment and are not production performance guarantees.
