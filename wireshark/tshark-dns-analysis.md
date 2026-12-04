# TShark DNS Traffic Analysis

## Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 (Windows 11)
- Tool: TShark 4.6.4
- Network Interface: any
- DNS Resolver: 10.255.255.254

## 1. Introduction

TShark is the command-line version of Wireshark. It is used to capture, inspect, and analyse network packets.

In this practical, I used TShark to capture DNS traffic, analyse DNS queries and responses, and identify DNS errors.

## 2. Listing Available Network Interfaces

**Command:**

```bash
tshark -D
```

**Observation:**

Listed available network capture interfaces, including:

- eth0
- any
- lo (Loopback)
- bluetooth-monitor
- nflog
- nfqueue

The `any` interface allows packet capture across available interfaces.

## 3. Generating DNS Traffic

**Command:**

```bash
nslookup example.com
```

**Output observations:**

- DNS Server: 10.255.255.254
- IPv4 address: 104.20.23.154
- IPv4 address: 172.66.147.243
- IPv6 address: 2606:4700:10::6814:179a
- IPv6 address: 2606:4700:10::ac42:93f3

**Observation:**

The DNS resolver successfully returned IPv4 and IPv6 addresses for example.com.

## 4. Capturing DNS Packets Using TShark

**Command:**

```bash
sudo tshark -i any -f "port 53" -c 10
```

Generated DNS traffic in another terminal:

```bash
nslookup example.com
```

**Command explanation:**

- `sudo`: Runs TShark with administrator privileges.
- `-i any`: Captures packets on available interfaces.
- `-f "port 53"`: Captures traffic using port 53.
- `-c 10`: Stops capture after 10 packets.

**Observation:**

Captured four DNS packets:

1. DNS A query.
2. DNS A response.
3. DNS AAAA query.
4. DNS AAAA response.

Only four packets were captured because the DNS lookup generated four matching packets.

## 5. Detailed DNS Packet Analysis

**Command:**

```bash
sudo tshark -i any -f "port 53" -c 4 -V
```

The `-V` option displays detailed packet information.

### Frame 1: DNS A Query

**Important observations:**

- Protocol: DNS
- Transport protocol: UDP
- Source port: 50139
- Destination port: 53
- Transaction ID: 0x810b
- Query: example.com
- Record type: A
- Recursion desired: Yes

**Meaning:**

The system requested the IPv4 address of example.com from the DNS resolver.

### Frame 2: DNS A Response

**Important observations:**

- Source port: 53
- Destination port: 50139
- Transaction ID: 0x810b
- Response code: No error
- Answer records: 2

**Returned IPv4 addresses:**

- 172.66.147.243
- 104.20.23.154

**TTL:** 124 seconds.

**Meaning:**

The DNS resolver successfully returned two IPv4 addresses.

The matching transaction ID connects this response to Frame 1.

### Frame 3: DNS AAAA Query

**Important observations:**

- Protocol: DNS
- Transport protocol: UDP
- Source port: 34720
- Destination port: 53
- Transaction ID: 0x9c42
- Query: example.com
- Record type: AAAA

**Meaning:**

The system requested the IPv6 addresses of example.com.

### Frame 4: DNS AAAA Response

**Important observations:**

- Source port: 53
- Destination port: 34720
- Transaction ID: 0x9c42
- Response code: No error
- Answer records: 2

**Returned IPv6 addresses:**

- 2606:4700:10::6814:179a
- 2606:4700:10::ac42:93f3

**TTL:** 204 seconds.

**Meaning:**

The DNS resolver successfully returned two IPv6 addresses.

The matching transaction ID connects this response to Frame 3.

## 6. Filtering DNS Queries Only

**Command:**

```bash
sudo tshark -i any -f "port 53" -Y "dns.flags.response == 0"
```

**Command explanation:**

- `-Y`: Applies a display filter.
- `dns.flags.response == 0`: Displays DNS query packets only.

**Observation:**

Captured two DNS queries:

1. A query for example.com.
2. AAAA query for example.com.

This filter helped separate DNS requests from DNS responses.

## 7. Filtering DNS Responses Only

**Command:**

```bash
sudo tshark -i any -f "port 53" -Y "dns.flags.response == 1"
```

**Command explanation:**

- `dns.flags.response == 1`: Displays DNS response packets only.

**Observation:**

Captured two DNS responses:

1. A response containing two IPv4 addresses.
2. AAAA response containing two IPv6 addresses.

Both responses were successful.

## 8. Analysing NXDOMAIN Responses

Generated a DNS request for a non-existent domain:

```bash
nslookup thisdomainshouldnotexist12345.com
```

Captured DNS responses using:

```bash
sudo tshark -i any -f "port 53" -Y "dns.flags.response == 1"
```

**Captured packet observation:**

```text
Standard query response
No such name
A thisdomainshouldnotexist12345.com
SOA a.gtld-servers.net
```

**Important observations:**

- Response: No such name
- Query type: A
- Domain: thisdomainshouldnotexist12345.com
- SOA information: a.gtld-servers.net

**Meaning:**

The DNS resolver returned an NXDOMAIN response.

NXDOMAIN stands for Non-Existent Domain. It indicates that the requested domain name does not exist in DNS.

### What is SOA?

SOA stands for Start of Authority.

It contains information about the authoritative DNS zone.

## 9. Important DNS Concepts Learned

### DNS

DNS stands for Domain Name System.

It translates human-readable domain names into IP addresses.

### A Record

Maps a domain name to an IPv4 address.

### AAAA Record

Maps a domain name to an IPv6 address.

### TTL

TTL stands for Time To Live.

It specifies how long a DNS record can remain in a cache before it should be refreshed.

### NXDOMAIN

Indicates that a requested domain name does not exist.

### SOA

SOA stands for Start of Authority.

It contains administrative information about a DNS zone.

### UDP Port 53

DNS commonly uses UDP port 53 for queries and responses. DNS can also use TCP in certain situations.

### Transaction ID

A transaction ID helps match a DNS response with its corresponding query.

## 10. Capture Filter vs Display Filter

### Capture Filter

Example:

```bash
-f "port 53"
```

A capture filter selects which packets are captured.

### Display Filter

Example:

```bash
-Y "dns.flags.response == 0"
```

A display filter selects which captured packets are displayed.

Both filters can be used together.

## 11. WSL2 DNS Observation

During packet capture, the DNS packets appeared with:

```text
10.255.255.254 → 10.255.255.254
```

The captured packets showed a loopback link-layer indication.

This is related to the DNS proxy mechanism used by WSL2.

DNS packets were visible through the `any` capture interface, even though an earlier capture on eth0 did not show the DNS traffic.

## 12. Cybersecurity Relevance

DNS traffic analysis is useful in network security monitoring and incident investigation.

Security analysts can inspect DNS traffic to:

- Identify suspicious domain lookups.
- Investigate unusual DNS query patterns.
- Detect repeated DNS failures.
- Investigate possible DNS tunnelling.
- Monitor communication with potentially malicious domains.
- Identify unexpected DNS responses.

Repeated NXDOMAIN responses may deserve investigation, but a single NXDOMAIN response does not necessarily indicate malicious activity.

## 13. Conclusion

In this practical, I used TShark to capture and analyse DNS traffic in Ubuntu running under WSL2.

I practised:

- Listing network interfaces.
- Capturing DNS packets.
- Inspecting detailed packet information.
- Identifying A and AAAA records.
- Filtering DNS queries and responses.
- Understanding DNS transaction IDs and TTL.
- Identifying NXDOMAIN responses.
- Understanding capture filters and display filters.

This practical helped me understand DNS communication and develop foundational network traffic analysis skills for cybersecurity.
