# DNS Packet Analysis Using tcpdump

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 (Windows 11)
- Packet Analysis Tool: tcpdump 4.99.6
- DNS Utility: nslookup

## 1. Introduction

DNS (Domain Name System) translates human-readable domain names into IP addresses.

In this practical exercise, tcpdump was used to capture and analyze DNS packets generated while looking up example.com.

## 2. Packet Capture

### Command 1: Capture DNS traffic on eth0

    sudo tcpdump -i eth0 -nn port 53

Observation:
No DNS packets were captured on eth0 during the test.

### Command 2: Capture DNS traffic on all interfaces

    sudo tcpdump -i any -nn port 53

### Command 3: Generate a DNS request

    nslookup example.com

Observation:
The DNS lookup successfully returned IPv4 and IPv6 addresses for example.com.

## 3. DNS Packet Analysis

Four DNS packets were captured on the loopback interface (lo).

- A query: Requests an IPv4 address.
- A response: Returned two IPv4 addresses.
- AAAA query: Requests an IPv6 address.
- AAAA response: Returned two IPv6 addresses.

DNS uses port 53.

## 4. Key Observations

- Interface: lo (loopback)
- Protocol: DNS
- Port: 53
- Packets captured: 4
- Packets dropped: 0
- DNS resolver: 10.255.255.254

## 5. Cybersecurity Relevance

DNS packet analysis helps security analysts:

- Identify suspicious domain lookups.
- Investigate potentially malicious network communication.
- Monitor DNS requests and responses.
- Understand communication between systems and DNS resolvers.

## 6. Conclusion

Successfully captured and analyzed DNS queries and responses using tcpdump in a WSL2 environment.
