# Tools and Technologies

This project uses multiple open-source security tools and technologies to demonstrate endpoint monitoring, network detection, centralized alerting, and incident investigation.

## 1. VirtualBox

**Version:** 7.2.8

VirtualBox provides the virtualization environment used to run the Windows, Kali Linux, Ubuntu Server, and Wazuh virtual machines.

## 2. Windows

Windows acts as the monitored endpoint in the lab. Sysmon and the Wazuh agent collect and forward endpoint security information.

## 3. Kali Linux

Kali Linux provides a separate environment for controlled security testing within the virtual lab.

## 4. Ubuntu Server

**Version:** 24.04.5 LTS

Ubuntu Server hosts Suricata, the Wazuh agent, and the Python scripts used for threat-intelligence lookup, enrichment, and incident-response simulation.

## 5. Wazuh

**Version:** 4.14.8

Wazuh provides centralized security monitoring through its Manager, Indexer, and Dashboard components.

It receives security events from monitored systems, evaluates detection rules, and presents alerts for investigation.

## 6. Sysmon

**Version:** 15.22

Sysmon is a Windows system monitoring service that records detailed endpoint activity.

The project uses:
- Event ID 1: Process creation.
- Event ID 3: Network connection.

These events provide endpoint telemetry for security monitoring and investigation.

## 7. Suricata

**Version:** 7.0.3

Suricata is a network threat detection engine.

The project uses a custom HTTP detection signature to identify controlled HTTP GET test traffic and generate alerts.

## 8. Python

Python is used to implement:
- IOC lookup.
- Threat-intelligence enrichment.
- Incident-response simulation.
- Incident logging.

## 9. JSON and JSONL

**JSON:** Stores the simulated IOC feed.

**JSONL:** Stores individual lookup, enrichment, and incident records, with one JSON object per line.

## 10. MITRE ATT&CK

MITRE ATT&CK is a knowledge base of adversary tactics and techniques.

The project's repeated failed-login detection scenario is mapped to:

**T1110 – Brute Force**

## Conclusion

These technologies work together to demonstrate selected endpoint detection, network monitoring, centralized security analysis, threat-intelligence enrichment, and incident-response concepts in a controlled virtual lab.
