# ICMP Flood Attack Detection Using Wireshark

## 1. Project Overview

This project focuses on analysing network traffic using Wireshark to identify suspicious ICMP traffic patterns associated with an ICMP Flood attack.

An ICMP Flood is a Denial-of-Service (DoS) technique in which a target receives an unusually high volume of ICMP packets, potentially affecting network availability and performance.

**Tool:** Wireshark  
**Protocol:** ICMP  
**Analysis Type:** Network Traffic Analysis  
**File Format:** PCAPNG

## 2. Investigation Objectives

- Identify unusual ICMP traffic patterns.
- Analyse ICMP Echo Request and Echo Reply packets.
- Identify source and destination IP addresses.
- Examine packet frequency and traffic volume.
- Understand potential DoS activity.
- Recommend suitable detection and mitigation methods.

## 3. Network Traffic Analysis

The supplied PCAPNG file is the source of this investigation.

| Indicator | Observation |
|---|---|
| Protocol | ICMP |
| Suspected source IP | 192.168.64.7 |
| Destination IP | 192.168.64.8 |
| Total ICMP packets | 21916 |
| Echo Requests | To be verified |
| Echo Replies | To be verified |
| Attack confirmation | Suspected ICMP Flood (requires packet-level verification) |

## 4. Wireshark Investigation

The following display filters can be used to investigate ICMP traffic.

| Purpose | Wireshark Filter |
|---|---|
| All ICMP packets | `icmp` |
| ICMP Echo Requests | `icmp.type == 8` |
| ICMP Echo Replies | `icmp.type == 0` |
| ICMP Destination Unreachable | `icmp.type == 3` |
| ICMP Time Exceeded | `icmp.type == 11` |

### Analysis Procedure

1. Open the PCAPNG file in Wireshark.
2. Apply the `icmp` display filter.
3. Identify the source and destination IP addresses.
4. Examine ICMP Echo Request packets.
5. Check packet frequency and repeated traffic patterns.
6. Compare Echo Requests and Echo Replies.
7. Use Statistics → Endpoints to examine communicating hosts.
8. Use Statistics → I/O Graphs to visualise traffic volume over time.

## 5. Indicators of Suspicious Activity

The following characteristics can indicate a possible ICMP Flood:

- Unusually high ICMP packet frequency.
- Repeated Echo Requests directed towards one destination.
- Significant traffic concentration from one or multiple sources.
- Increased network traffic volume.
- Potential degradation of network availability.

These indicators should be correlated with network baselines and other security logs before confirming an attack.

## 6. Security Impact

An ICMP Flood can potentially cause:

- Network congestion.
- Increased bandwidth consumption.
- High resource utilisation.
- Network latency.
- Reduced availability of network services.

## 7. Detection and Monitoring

A SOC analyst can monitor ICMP traffic using:

- Wireshark for packet-level investigation.
- IDS/IPS for suspicious traffic detection.
- SIEM solutions for event correlation.
- Network monitoring systems for traffic-volume analysis.

A detection rule can identify unusually high ICMP packet rates to a destination within a defined time window.

Thresholds should be based on normal network behaviour to minimise false positives.

## 8. Mitigation Recommendations

1. Configure appropriate firewall rules.
2. Apply ICMP rate limiting where suitable.
3. Monitor unusual traffic spikes.
4. Use IDS/IPS detection rules.
5. Implement network segmentation.
6. Coordinate with the network team during suspected DoS incidents.
7. Review traffic patterns and preserve relevant security logs.

## 9. Final Conclusion

This project demonstrates how Wireshark can be used to investigate ICMP traffic and identify patterns that may indicate a Denial-of-Service attack.

The analysis focuses on ICMP packet types, source and destination addresses, traffic frequency, and packet distribution.

Final attack confirmation requires verification of the actual packet statistics and traffic patterns in the supplied capture.
