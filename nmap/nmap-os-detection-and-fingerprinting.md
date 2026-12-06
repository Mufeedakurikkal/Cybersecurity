# Nmap OS Detection and Fingerprinting

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 (Windows 11)
- Tool: Nmap 7.98
- Architecture: x86_64
- Target: 127.0.0.1 (localhost)

## 1. Introduction

Nmap (Network Mapper) is an open-source network scanning tool used for network discovery and security auditing.

OS detection is used to estimate the operating system of a target by analysing its network responses.

Nmap uses TCP/IP fingerprinting to compare the target's responses with its fingerprint database.

## 2. Basic OS Detection

Command:

```bash
sudo nmap -O 127.0.0.1
```

Observation:
- Host was up.
- All 1000 scanned TCP ports were closed.
- Nmap could not identify a specific operating system.
- Too many fingerprints matched the host.

Result:

OS detection was unsuccessful because the available network responses were insufficient for a confident identification.

## 3. Checking Actual Operating System Information

Command:

```bash
uname -a
```

Output:

```text
Linux DESKTOP-EBVLQT0 6.18.58.1-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026 x86_64 GNU/Linux
```

Observation:

The actual environment was Ubuntu running inside WSL2 with Linux kernel version 6.18.58.1.

## 4. Combined OS and Service Detection

Command:

```bash
sudo nmap -O -sV 127.0.0.1
```

Observation:
- All 1000 scanned TCP ports were closed.
- No running services were identified.
- Nmap could not identify a specific operating system.

Options:
- `-O`: Enables OS detection.
- `-sV`: Enables service and version detection.

## 5. Creating a Temporary HTTP Server

Started a local Python HTTP server:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Output:

```text
Serving HTTP on 127.0.0.1 port 8000
```

Verified the listening port:

```bash
ss -tuln | grep 8000
```

Output:

```text
tcp LISTEN 0 5 127.0.0.1:8000 0.0.0.0:*
```

Observation:

The Python HTTP server was listening on TCP port 8000.

## 6. OS and Service Detection on Port 8000

Command:

```bash
sudo nmap -O -sV -p 8000 127.0.0.1
```

Observation:

```text
8000/tcp open http SimpleHTTPServer 0.6 (Python 3.14.4)
```

Nmap identified:
- Port 8000 as open.
- HTTP as the service.
- Python SimpleHTTPServer 0.6 as the server software.
- Python version 3.14.4.

Nmap also produced Linux OS fingerprint guesses. Its highest reported match was Linux 5.0–6.2 (97%).

This percentage represents a fingerprint match score, not a guarantee that the operating system is running that version.

Nmap warned that OS detection could be unreliable because it could not find at least one open and one closed port.

## 7. Scanning One Open and One Closed Port

Command:

```bash
sudo nmap -O -sV -p 8000,9000 127.0.0.1
```

Output:

```text
PORT     STATE  SERVICE    VERSION
8000/tcp open   http       SimpleHTTPServer 0.6 (Python 3.14.4)
9000/tcp closed cslistener

No exact OS matches for host
```

Observation:

- Port 8000 was open.
- Port 9000 was closed.
- Nmap identified the HTTP service on port 8000.
- Nmap generated a TCP/IP fingerprint but could not find an exact OS match.

Even with one open and one closed port, OS identification was not successful.

## 8. Understanding TCP/IP Fingerprinting

Nmap analyses different network characteristics to estimate the operating system.

Some characteristics include:
- TCP sequence numbers.
- TCP window sizes.
- TCP flags.
- IP packet responses.
- Network response behaviour.

Nmap compares these characteristics with its existing OS fingerprint database.

## 9. Important Findings

1. Nmap can attempt OS detection using the `-O` option.
2. The `-sV` option helps identify running services and their versions.
3. Open and closed ports can provide useful information for OS fingerprinting.
4. Nmap may produce OS guesses without identifying an exact operating system.
5. WSL2 networking behaviour can affect OS fingerprinting accuracy.
6. OS detection results are estimates and should not be treated as confirmed operating system information.

## 10. Cybersecurity Relevance

OS detection is useful during authorised network assessments.

Security professionals can use this information to:
- Understand the systems present on a network.
- Identify potential operating system versions.
- Support vulnerability assessment.
- Understand exposed services.
- Plan further security testing.

## Conclusion

In this practical, I explored Nmap OS detection and TCP/IP fingerprinting.

I performed OS detection, combined OS and service detection, created a temporary Python HTTP server, and scanned open and closed ports.

Although Nmap identified the HTTP service and generated Linux OS fingerprint guesses, it could not identify the exact operating system.

This practical helped me understand both the capabilities and limitations of Nmap OS detection.

All scans were performed against my own local WSL2 environment.
