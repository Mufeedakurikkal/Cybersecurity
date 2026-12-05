# Nmap Network Scanning and Host Discovery

## Environment

- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 on Windows 11
- Tool: Nmap 7.98
- Network Interface: eth0
- Target: Local WSL network

## 1. Introduction

Host discovery is the process of identifying active devices on a network.

In cybersecurity, host discovery helps security analysts understand which systems are available within a network before performing further security assessments.

Nmap provides the `-sn` option to discover active hosts without performing a port scan.

In this practical, I explored host discovery, identified my local IP address and default gateway, and performed network discovery on a smaller subnet.

All scans were performed against my own WSL environment.

## 2. Identify the Local IP Address

Command:

```bash
ip -4 addr show eth0
```

Observed output:

```text
2: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc mq state UP group default qlen 1000
    altname enx00155da57db8
    inet 172.19.236.163/20 brd 172.19.239.255 scope global eth0
       valid_lft forever preferred_lft forever
```

### Observation

- IP Address: `172.19.236.163`
- Subnet Prefix: `/20`
- Broadcast Address: `172.19.239.255`
- Network Interface: `eth0`
- Network Address: `172.19.224.0/20`

The IP address identifies my WSL machine within its virtual network.

## 3. Perform Host Discovery on Localhost

Command:

```bash
nmap -sn 172.19.236.163
```

Observed output:

```text
Nmap scan report for 172.19.236.163
Host is up (0.00029s latency).
Nmap done: 1 IP address (1 host up) scanned in 0.50 seconds
```

### Observation

Nmap successfully identified my local WSL machine as active.

The `-sn` option performs host discovery without scanning TCP ports.

The host responded to Nmap's discovery probes.

## 4. Identify the Default Gateway

Command:

```bash
ip route
```

Observed output:

```text
default via 172.19.224.1 dev eth0 proto kernel onlink
172.19.224.0/20 dev eth0 proto kernel scope link src 172.19.236.163
```

### Observation

The routing table provided the following information:

- Default Gateway: `172.19.224.1`
- Network: `172.19.224.0/20`
- Interface: `eth0`
- Source IP: `172.19.236.163`

The default gateway is used to forward traffic to destinations outside the local subnet.

## 5. Perform Host Discovery on the Gateway

Command:

```bash
nmap -sn 172.19.224.1
```

Observed output:

```text
Note: Host seems down. If it is really up, but blocking our ping probes, try -Pn
Nmap done: 1 IP address (0 hosts up) scanned in 3.01 seconds
```

### Observation

Nmap reported that the gateway seemed down.

However, this does not necessarily mean that the gateway is offline.

Some devices and network configurations block or do not respond to the discovery probes used by Nmap.

Therefore, a host may be active even when Nmap cannot discover it using normal probes.

## 6. Skip Host Discovery Using -Pn

Command:

```bash
nmap -Pn -sn 172.19.224.1
```

Observed output:

```text
Nmap scan report for DESKTOP-EBVLQT0.mshome.net (172.19.224.1)
Host is up.
Nmap done: 1 IP address (1 host up) scanned in 0.00 seconds
```

### Observation

Nmap reported the gateway as up after using the `-Pn` option.

The `-Pn` option skips the normal host-discovery stage and treats the target as online.

It is important to understand that `-Pn` does not independently verify whether the target responds to network probes. It simply assumes the target is online.

## 7. Attempt Host Discovery Across the /20 Network

Command:

```bash
nmap -sn 172.19.224.0/20
```

### Observation

The terminal displayed the Nmap scan start message, but no host results or normal completion summary were captured.

A `/20` network contains 4,096 total IP addresses.

No conclusion was drawn from this incomplete scan attempt.

## 8. Perform Host Discovery on a Smaller /24 Network

To perform discovery on a smaller network range, I used the following command:

```bash
nmap -sn -T4 --max-retries 1 172.19.236.0/24
```

Observed output:

```text
Starting Nmap 7.98 ( https://nmap.org ) at 2026-12-05 13:54 +0000
Nmap scan report for 172.19.236.163
Host is up (0.000036s latency).
Nmap done: 256 IP addresses (1 host up) scanned in 21.17 seconds
```

### Observation

- Total IP addresses scanned: 256
- Active hosts detected: 1
- Detected host: `172.19.236.163`
- Scan duration: 21.17 seconds

Nmap identified my WSL machine as the only host responding to the discovery probes.

This does not prove that no other devices exist in the network. Other devices may block or ignore the discovery probes.

### Understanding the Command

- `nmap`: Network scanning tool.
- `-sn`: Performs host discovery without port scanning.
- `-T4`: Uses a faster timing template.
- `--max-retries 1`: Limits probe retransmissions.
- `172.19.236.0/24`: Specifies the network range to scan.

## 9. Key Concepts Learned

### Host Discovery

The process of identifying active devices on a network.

### CIDR Notation

CIDR (Classless Inter-Domain Routing) represents IP network ranges using prefix lengths.

Examples:

- `/20`: Represents a larger network range.
- `/24`: Represents a network containing 256 total IP addresses.

### Open and Active Hosts

A host reported as up has responded to the discovery method used by Nmap.

### Nmap -sn

Performs host discovery without scanning ports.

### Nmap -Pn

Skips host discovery and assumes the target is online.

### Nmap Timing Template -T4

Uses a more aggressive timing template to speed up scanning.

### Maximum Retries

The `--max-retries` option controls how many times Nmap retransmits probes when it does not receive a response.

## 10. Cybersecurity Relevance

Host discovery is an important part of network security assessments.

Security analysts use host discovery to:

- Identify active systems in an authorized network.
- Understand the network environment.
- Build an inventory of reachable devices.
- Prepare for further authorized port scanning.
- Identify systems that may require additional investigation.

Host discovery results must be interpreted carefully because firewalls, network filtering and device configurations can affect responses.

## 11. Conclusion

In this practical, I learned how to use Nmap for network host discovery.

I identified my local IP address, found the default gateway, tested host discovery using different options and scanned a smaller subnet.

I also learned why a host may appear down during normal discovery but be treated as online when using `-Pn`.

This practical improved my understanding of Nmap, IP addressing, CIDR notation and basic network reconnaissance.

## 12. Authorization and Safety

All practical exercises were performed within my own WSL environment.

Network scanning should only be performed on systems and networks that you own or have explicit permission to assess.
