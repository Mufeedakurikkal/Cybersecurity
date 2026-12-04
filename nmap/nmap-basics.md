# Nmap Basics – Hands-on Practice

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 (Windows 11)
- Tool: Nmap 7.98

## 1. Nmap Installation

Commands:
```bash
sudo apt update
sudo apt install nmap
## 3. Service and Version Detection

Command:
```bash
nmap -sV localhost
```

Purpose:
Attempts to identify services and their versions running on open ports.

Observation:
All 1,000 scanned ports were closed. No services were identified.

## 4. Scanning Specific Ports

Command:
```bash
nmap -p 22,80,443 localhost
```

Purpose:
Scans selected TCP ports.

Ports tested:
- Port 22: SSH
- Port 80: HTTP
- Port 443: HTTPS

Observed results:
All three ports were closed.

## 5. Scanning Using the Local IP Address

Command:
```bash
nmap 172.19.236.163
```

Purpose:
Scans the local WSL machine using its IPv4 address.

Observation:
- Host status: Up.
- 1,000 TCP ports scanned.
- All scanned ports were closed.
## 6. Host Discovery

Command:
```bash
nmap -sn 172.19.236.163
```

Purpose:
Checks whether a host is reachable without performing a port scan.

Observed results:
- Host status: Up.
- One IP address scanned.
- No port scan performed.

Observation:
Nmap successfully detected the local WSL machine.

## Cybersecurity Relevance

These practical exercises helped develop an understanding of:

- Network scanning.
- Host discovery.
- Open and closed ports.
- Service and version detection.
- TCP port scanning.
- Local IP address scanning.
- Basic network reconnaissance.

Nmap is useful for network discovery, security assessments and identifying exposed network services.

## Conclusion

Completed beginner-level Nmap practical exercises using Ubuntu on WSL2.

Practised basic scans, service detection, specific port scanning and host discovery against my own system.

