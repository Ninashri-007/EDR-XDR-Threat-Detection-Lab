# Project Limitations

This project demonstrates selected Endpoint Detection and Response (EDR) and Extended Detection and Response (XDR) concepts in a controlled virtual lab. The following limitations apply to the current implementation.

## 1. Manual Cross-Source Correlation

Windows Sysmon events and Suricata alerts were compared manually using IP addresses, ports, protocols, and timestamps.

Automated correlation across multiple telemetry sources was not implemented.

## 2. Simulated Threat Intelligence

The IOC feed used in this project is a locally maintained simulated JSON dataset.

It is not connected to a live threat-intelligence service. Therefore, lookup results demonstrate the enrichment workflow rather than real-time threat intelligence.

## 3. Simulated Incident Response

The Python incident-response component records a recommended response action.

It does not:
- Block IP addresses.
- Modify firewall rules.
- Isolate endpoints.
- Automatically remediate threats.

No actual network changes are performed by the response simulation.

## 4. Controlled Lab Environment

The project was tested in a virtualized environment using VirtualBox, Windows, Ubuntu Server, Kali Linux, Wazuh, Sysmon, and Suricata.

Results may differ in larger or production environments.

## 5. Limited Detection Coverage

The custom detection rules cover selected test scenarios, including repeated failed logins, file-integrity changes, and a controlled HTTP request.

They do not provide comprehensive detection for every attack technique or threat category.

## 6. Future Improvements

Possible future enhancements include:

- Automated correlation of endpoint and network events.
- Integration with a real threat-intelligence source.
- Carefully controlled automated response actions.
- Additional detection rules and attack scenarios.
- Evaluation with a larger number of test cases.
- More extensive performance and scalability testing.

## Conclusion

The project is an academic demonstration of selected EDR/XDR capabilities. Its limitations define the current scope and provide clear directions for future development.
