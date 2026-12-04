# TCP Three-Way Handshake Analysis

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 (Windows 11)
- Tool: tcpdump 4.99.6
- Test website: example.com
- Protocol: HTTPS (TCP port 443)

## 1. Capturing HTTPS Traffic

Command:

```bash
sudo tcpdump -i any -nn 'tcp port 443'
```

Generated HTTPS traffic using:

```bash
curl -I https://example.com
```

Observation:
- The server returned HTTP/2 200.
- TCP traffic on port 443 was captured.
- The capture showed communication between the local system and the remote server.

## 2. Understanding the TCP Three-Way Handshake

The capture showed these three packets:

1. **SYN [S]** – The client requests to establish a TCP connection.
2. **SYN-ACK [S.]** – The server acknowledges the request and responds.
3. **ACK [.]** – The client acknowledges the server's response.

These three steps establish a TCP connection.

## 3. TCP Flags Observed

| Flag | Meaning |
|---|---|
| [S] | SYN |
| [S.] | SYN + ACK |
| [.] | ACK |
| [P.] | PSH + ACK |
| [F.] | FIN + ACK |

The FIN flag is used when closing a TCP connection.

## 4. Filtering TCP SYN and ACK Packets

Command:

```bash
sudo tcpdump -i any -nn 'tcp port 443 and (tcp[tcpflags] & (tcp-syn|tcp-ack) != 0)'
```

Observation:
- Captured TCP packets containing either the SYN or ACK flag.
- The capture included handshake packets as well as later data and acknowledgement packets.
- The filter does not capture only the three handshake packets because many TCP packets also contain the ACK flag.

## 5. Cybersecurity Relevance

Understanding TCP handshakes helps security analysts:
- Understand how network connections are established.
- Identify TCP connection attempts.
- Analyse network traffic during investigations.
- Recognise unusual connection patterns.

## Conclusion

Successfully captured HTTPS traffic and observed the TCP three-way handshake using tcpdump. Identified SYN, SYN-ACK, and ACK packets and practised filtering TCP traffic using flags.

HTTPS application data is encrypted, but TCP packet headers and flags remain visible.
