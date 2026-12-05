# Nmap Port Scanning and Service Detection

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 on Windows 11
- Tool: Nmap 7.98
- Target: Localhost (`127.0.0.1`)

## 1. Introduction

This practical demonstrates how Nmap identifies open and closed TCP ports and detects services running on open ports.

All scans in this exercise were performed against my own local WSL environment.

## 2. Start a Local HTTP Server

Started a temporary Python HTTP server on port 8000:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

The server displayed:

```text
Serving HTTP on 127.0.0.1 port 8000
```

## 3. Scan Port 8000

Command:

```bash
nmap -p 8000 127.0.0.1
```

Observed result:

```text
PORT     STATE SERVICE
8000/tcp open  http-alt
```

### Observation

Port 8000 was reported as **open** because the temporary Python HTTP server was listening on that port.

## 4. Detect the Service and Version

Command:

```bash
nmap -sV -p 8000 127.0.0.1
```

Observed result:

```text
PORT     STATE SERVICE VERSION
8000/tcp open  http    SimpleHTTPServer 0.6 (Python 3.14.4)
```

### Observation

The `-sV` option enables service and version detection. Nmap identified the HTTP service and reported the Python SimpleHTTPServer version information.

## 5. Scan a Closed Port

Scanned port 9000, where no service was started:

```bash
nmap -p 9000 127.0.0.1
```

Observed result:

```text
PORT     STATE  SERVICE
9000/tcp closed cslistener
```

### Observation

Port 9000 was **closed**. The host was reachable, but no application was listening on that port.

## 6. Stop the HTTP Server and Scan Again

Stopped the Python HTTP server using `Ctrl + C` in the terminal where it was running.

Then scanned port 8000 again:

```bash
nmap -p 8000 127.0.0.1
```

Observed result:

```text
PORT     STATE  SERVICE
8000/tcp closed http-alt
```

### Observation

Port 8000 changed from **open** to **closed** after the Python HTTP server was stopped.

## 7. Key Concepts Learned

- **Open port:** An application is listening and accepting connections on the port.
- **Closed port:** The host is reachable, but no application is listening on the port.
- **Service detection (`-sV`):** Nmap probes open ports to identify the service and, where possible, its version.
- **Attack surface:** Exposed services can increase a system's attack surface. Unexpected or unnecessary services should be investigated.

## 8. Cybersecurity Relevance

Port scanning helps security analysts identify services exposed on a system. Service and version detection can help identify outdated or unexpected software that may need further investigation.

A port being open does not automatically mean it is vulnerable. Findings should be assessed in context.

## 9. Important Note

Only scan systems and networks that you own or have explicit permission to test.
