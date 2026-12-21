# FTP Brute-Force Attack Detection Using Wireshark

## 1. Project Overview

This project analyses a network packet capture (`FTP Brute-force detection.pcapng`) to identify suspicious FTP authentication activity. The investigation focuses on repeated login attempts, FTP server responses, and evidence of a potentially successful authentication.

**Tool:** Wireshark  
**Protocol:** FTP  
**Transport:** TCP  
**Service Port:** 21  
**Analysis Type:** Network Traffic Analysis / Brute-Force Detection

## 2. Investigation Summary

The packet capture contains repeated FTP authentication attempts from one client to an FTP server.

| Indicator | Observation |
|---|---|
| Suspected source host | `192.168.64.7` |
| Destination FTP server | `192.168.64.8` |
| Destination port | TCP/21 |
| FTP authentication attempts | 1,312 |
| Failed authentication responses | 1,311 |
| Successful authentication responses | 1 |
| Overall assessment | FTP brute-force activity observed; one login was accepted |

The counts above were obtained by examining the FTP control-channel commands and server responses in the supplied capture. The packet capture contains 10,426 captured packets.

## 3. Evidence and Analysis

### 3.1 Repeated authentication attempts

The client repeatedly sent FTP `USER` and `PASS` commands to the server. The repeated authentication activity across multiple TCP connections is consistent with password-guessing or brute-force behaviour.

The report does not reproduce the passwords observed in the capture because FTP authentication data is transmitted in cleartext in this traffic.

### 3.2 FTP server responses

The server returned the following response codes during the investigation:

| FTP response | Meaning | Observation |
|---|---|---|
| `331` | Username accepted; password required | Repeated during authentication |
| `530` | Login authentication failed | 1,311 responses |
| `230` | User logged in | 1 response |

The `230` response is evidence that the server accepted one authentication attempt. This should be treated as a potentially compromised account until the account owner and the legitimacy of the login are verified.

### 3.3 Cleartext authentication risk

The capture shows FTP authentication commands and their associated data in readable form. Traditional FTP does not encrypt its control-channel traffic.

This creates a confidentiality risk: anyone able to capture the traffic may be able to inspect authentication information. Do not publish raw packet captures containing real credentials in a public repository.

## 4. Wireshark Investigation

The following display filters can help reproduce the investigation in Wireshark:

| Purpose | Display filter |
|---|---|
| FTP traffic | `ftp` |
| FTP control traffic on port 21 | `tcp.port == 21` |
| FTP request commands | `ftp.request.command` |
| FTP response codes | `ftp.response.code` |
| Failed FTP responses | `ftp.response.code == 530` |
| Successful FTP responses | `ftp.response.code == 230` |

To investigate:

1. Open the PCAPNG file in Wireshark.
2. Filter for FTP traffic using `ftp`.
3. Identify the client and FTP server addresses.
4. Inspect repeated `USER` and `PASS` commands.
5. Review server response codes, especially `530` and `230`.
6. Follow the relevant TCP stream to understand the authentication sequence.
7. Record the source, destination, frequency, and outcome of the attempts.

Filter-field availability can vary with Wireshark versions and protocol dissection. If a field is not recognised, use the packet details pane and the broader `ftp` or `tcp.port == 21` filters.

## 5. Security Impact

The observed activity presents several security concerns:

- Repeated password guessing can lead to unauthorised account access.
- One successful authentication response was observed.
- Cleartext FTP can expose authentication information to network observers.
- A compromised FTP account may expose files or allow unauthorised file operations, depending on account permissions.

## 6. Recommended Mitigations

1. Disable FTP if it is not required.
2. Replace traditional FTP with SFTP or FTPS, using appropriately configured encryption.
3. Reset the password of the account associated with the accepted login.
4. Review FTP server logs and account activity around the event.
5. Restrict FTP access to trusted hosts or approved network segments.
6. Apply account lockout, rate limiting, or equivalent authentication protections where appropriate.
7. Monitor repeated authentication failures and alert on unusual login patterns.
8. Apply least-privilege permissions to file-transfer accounts.

## 7. Detection Logic

A basic detection rule for a SOC monitoring workflow could be:

- Group FTP authentication failures by source IP and destination server.
- Count `530` responses within a defined time window.
- Generate an alert when the failure count exceeds an organisation-defined threshold.
- Escalate the alert if a `230` successful login follows a burst of failures.
- Correlate the activity with server authentication logs to validate the account and session.

Thresholds should be tuned to the organisation's normal FTP usage to reduce false positives.

## 8. Final Conclusion

The packet capture provides evidence of repeated FTP authentication attempts from `192.168.64.7` against `192.168.64.8` on TCP port 21.

A total of 1,312 authentication attempts were identified. The server returned 1,311 failed-login responses (`530`) and one successful-login response (`230`).

The activity is consistent with an FTP brute-force attack, and the accepted login requires further investigation. The use of unencrypted FTP also exposes authentication data to potential interception.

**SOC Analyst Takeaway:** Repeated authentication failures followed by a successful login should be investigated as a high-priority security event.

---

## Repository Safety Note

This report is based on the supplied PCAPNG file. Before publishing evidence publicly:

- Do not upload an unredacted capture containing credentials, session data, or sensitive internal information.
- Use sanitised screenshots that do not reveal passwords or private information.
- Keep the original capture in a private, access-controlled location.
- Clearly label this as a lab investigation if the traffic was generated in a controlled environment.

## Skills Demonstrated

- Wireshark packet analysis
- FTP protocol analysis
- TCP traffic inspection
- Authentication failure and success identification
- Brute-force activity detection
- Basic SOC investigation and incident reporting
