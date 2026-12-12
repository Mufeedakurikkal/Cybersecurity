# Nmap Firewall Detection and Port State Analysis

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2
- Nmap Version: 7.98
- Firewall Tool: UFW 0.36.2
- Target: 127.0.0.1 (localhost)

## 1. Introduction

Firewalls monitor and control incoming and outgoing network traffic based on security rules.

Nmap can help security analysts understand how ports respond to network probes.

This practical explored firewall status, listening services, TCP and UDP scanning, and Nmap port-state detection.

## 2. Installing UFW

Command:

```bash
sudo apt update
sudo apt install ufw
```

UFW was installed successfully along with its dependencies.

## 3. Checking Firewall Status

Command:

```bash
sudo ufw status verbose
```

Observation:

- Firewall status: Inactive.
- UFW was installed but was not enforcing firewall rules.

The firewall was intentionally left inactive to avoid changing WSL2 network behaviour.

## 4. Inspecting Firewall Rules

Command:

```bash
sudo ufw show raw
```

Observation:

The displayed IPv4 and IPv6 firewall chains showed ACCEPT policies for INPUT, OUTPUT and FORWARD.

The packet counters were zero at the time of inspection.

## 5. Identifying Listening Ports

Command:

```bash
sudo ss -tulnp
```

Observed services:

| Port | Protocol | Service |
|---|---|---|
| 53 | TCP | systemd-resolve (DNS) |
| 53 | UDP | DNS resolver |
| 323 | UDP | chronyd |

The output showed DNS and time-synchronisation services listening on the local system.

## 6. TCP Port Scanning

Command:

```bash
sudo nmap -sV -p 53,323 127.0.0.1
```

Results:

| Port | Protocol | State |
|---|---|---|
| 53 | TCP | Closed |
| 323 | TCP | Closed |

Observation:

The TCP scan reported both ports as closed.

Although services were visible in the socket listing, the protocol and listening address must be considered when interpreting scan results.

Port 323 was listening on UDP, not TCP.

## 7. UDP Port Scanning

Command:

```bash
sudo nmap -sU -sV -p 53,323 127.0.0.1
```

Results:

| Port | Protocol | State |
|---|---|---|
| 53 | UDP | Closed |
| 323 | UDP | Open\|filtered |

Observation:

- Port 53/UDP was reported as closed.
- Port 323/UDP was reported as open|filtered.
- The scan completed in 100.13 seconds.

## 8. Investigating Port State Reasons

Command:

```bash
sudo nmap -sU -p 323 --reason 127.0.0.1
```

Result:

```text
323/udp open|filtered unknown no-response
```

Observation:

Nmap did not receive a response to its UDP probe.

The open|filtered state means Nmap could not determine whether the port was open or filtered.

The absence of a response does not prove that a firewall blocked the packet.

## 9. Understanding Nmap Port States

| State | Meaning |
|---|---|
| Open | A service is accepting connections or responding on the port. |
| Closed | The port is reachable, but no service is accepting connections. |
| Filtered | Nmap cannot determine the port state because packet filtering prevents a clear response. |
| Open\|filtered | Nmap cannot distinguish between an open port and a filtered port. |

## 10. Final Firewall Verification

Command:

```bash
sudo ufw status verbose
```

Observation:

UFW remained inactive throughout the practical.

Therefore, the open|filtered result on UDP port 323 cannot be attributed to UFW.

## 11. Cybersecurity Relevance

Firewall and port-state analysis helps security professionals:

- Identify exposed network services.
- Understand how network filtering affects scan results.
- Investigate unexpected port responses.
- Distinguish TCP and UDP behaviour.
- Interpret ambiguous scan results carefully.

## 12. Conclusion

This practical provided hands-on experience with UFW inspection, Linux listening sockets, TCP and UDP scanning, and Nmap port-state analysis.

I learned that a listening UDP port does not necessarily respond to every probe and that open|filtered does not automatically indicate firewall blocking.

All experiments were performed against my own local WSL2 environment.

