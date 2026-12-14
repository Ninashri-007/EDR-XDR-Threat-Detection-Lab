# EDR/XDR Lab Architecture

## 1. Overview

The project implements a virtualized security monitoring lab combining endpoint telemetry, network threat detection, centralized monitoring, threat intelligence enrichment, and simulated incident response.

## 2. Architecture Components

### Windows Endpoint
- Runs the Windows operating system.
- Uses Sysmon to collect endpoint activity.
- Uses the Wazuh agent to forward security events.

### Kali Linux
- Provides a separate Linux environment for controlled security testing.

### Ubuntu Server
- Runs Suricata for network traffic monitoring.
- Runs a Wazuh agent.
- Hosts Python scripts for IOC lookup, enrichment, and incident-response simulation.

### Wazuh Server
- Runs Wazuh Manager, Indexer, and Dashboard.
- Receives and analyses security events from monitored systems.
- Provides centralized alert visibility.

## 3. Data Flow

1. Sysmon collects process and network activity from Windows.
2. The Windows Wazuh agent forwards relevant events to the Wazuh Manager.
3. Suricata monitors network traffic and generates alerts for matching rules.
4. The Ubuntu Wazuh agent forwards Suricata alerts to the Wazuh Manager.
5. Wazuh analyses incoming events and displays relevant alerts in its dashboard.
6. Investigators manually compare endpoint and network events.
7. Python scripts perform IOC lookup and enrichment using a simulated JSON feed.
8. The incident-response script records simulated response recommendations.

## 4. Main Technologies

| Component | Technology | Purpose |
|---|---|---|
| Virtualization | VirtualBox | Hosts the virtual lab |
| Endpoint monitoring | Sysmon | Collects Windows telemetry |
| Central monitoring | Wazuh | Analyses and displays security events |
| Network detection | Suricata | Detects selected network activity |
| Security testing | Kali Linux | Separate testing environment |
| Server environment | Ubuntu Server | Runs network monitoring and Python scripts |
| Automation and enrichment | Python | IOC lookup and response simulation |
| Threat classification | MITRE ATT&CK | Maps selected detection scenarios |

## 5. Architecture Scope

The implementation demonstrates selected EDR/XDR capabilities in a controlled academic environment.

Cross-source correlation is performed manually. Threat intelligence uses a simulated feed, and incident response records recommendations without making actual network changes.
