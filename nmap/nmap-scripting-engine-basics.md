# Nmap Scripting Engine (NSE) Basics

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2
- Tool: Nmap 7.98
- Target: 127.0.0.1 (Localhost)
- Test Service: Python HTTP Server (Port 8000)

## 1. Introduction

Nmap Scripting Engine (NSE) allows Nmap to execute scripts to gather information, identify services, and perform security checks on network targets.

NSE scripts are stored in `/usr/share/nmap/scripts/` and use the `.nse` extension.

## 2. Available Scripts

Checked the availability of three scripts:

```bash
ls /usr/share/nmap/scripts/ | grep -E 'http-title|http-headers|ssh-hostkey'
```

Results:
- `http-title.nse`
- `http-headers.nse`
- `ssh-hostkey.nse`

## 3. HTTP Server Setup

Started a local Python HTTP server:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

The server listened on localhost port 8000.

## 4. HTTP Title Detection

Command:

```bash
nmap --script http-title -p 8000 127.0.0.1
```

Observation:

```text
8000/tcp open http-alt
_http-title: Directory listing for /
```

The script successfully retrieved the webpage title.

## 5. HTTP Header Detection

Command:

```bash
nmap --script http-headers -p 8000 127.0.0.1
```

Observed response headers:

```text
Server: SimpleHTTP/0.6 Python/3.14.4
Content-type: text/html; charset=utf-8
Content-Length: 633
```

Observation:

The script identified the web server software, response content type, and content length.

The request type was HEAD, which retrieves HTTP headers without downloading the complete response body.

## 6. SSH Host Key Script

Checked whether SSH was listening:

```bash
sudo ss -tlnp | grep ':22'
```

Checked whether the SSH server executable was available:

```bash
which sshd
```

Observation:

No SSH server was found listening on port 22, and the `sshd` executable was not available.

Therefore, the `ssh-hostkey` script was identified but not executed.

## 7. Cybersecurity Relevance

NSE scripts help security analysts:

- Gather information about network services.
- Identify web server technologies.
- Inspect HTTP response headers.
- Perform security assessments.
- Discover potential misconfigurations.

Exposed server information can help security analysts understand the technologies running on a system. It may also provide useful information to attackers.

## 8. Conclusion

Successfully practised Nmap Scripting Engine using the `http-title` and `http-headers` scripts against a local HTTP server.

Learned how NSE scripts retrieve webpage titles and HTTP response headers.

All tests were performed against a locally controlled system.
