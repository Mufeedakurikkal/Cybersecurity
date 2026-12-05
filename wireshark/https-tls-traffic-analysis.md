HTTPS and TLS Traffic Analysis Using TShark
Environment
- Operating System: Ubuntu 26.04.1 LTS
- Platform: WSL2 (Windows 11)
- Tool: TShark 4.6.4
- Network Interface: any
- Target Website: example.com
- Protocol: HTTPS
- Port: TCP 443
1. Objective
To capture and analyze HTTPS traffic using TShark and understand how TLS establishes secure communication between a client and a server.

The objectives include:
- Capturing HTTPS packets.
- Understanding the TCP three-way handshake.
- Identifying TLS Client Hello and Server Hello.
- Observing encrypted Application Data.
- Extracting Server Name Indication (SNI).
2. Capturing HTTPS Traffic
Command:
sudo tshark -i any -f "tcp port 443" -c 20
Generated HTTPS traffic using:
curl -I https://example.com
Observation
Successfully captured 20 packets related to HTTPS communication.

The capture displayed:
- TCP SYN
- TCP SYN, ACK
- TCP ACK
- TLS Client Hello
- TLS Server Hello
- TLS Application Data
The connection used TCP port 443, which is commonly used for HTTPS.
3. TCP Three-Way Handshake
The first three packets established the TCP connection.
Packet	Flag	Description
1	SYN	Client requests a connection
2	SYN, ACK	Server acknowledges the request
3	ACK	Client confirms the connection


Observation
The TCP three-way handshake completed successfully before TLS communication began.
4. TLS Handshake Analysis
Command:
sudo tshark -i any -f "tcp port 443" -Y "tls.handshake"
Observed Packets
Client Hello
172.19.236.163 → 104.20.23.154
TLSv1.2 Client Hello (SNI=example.com)
Observations:
- Sent from the local system to the server.
- Initiates TLS negotiation.
- Contains Server Name Indication (SNI).
- Identifies the requested hostname as example.com.
Server Hello
104.20.23.154 → 172.19.236.163
TLSv1.3 Server Hello
Observations:
- Sent from the server to the local system.
- Responds to the TLS negotiation.
- The packet capture identified TLS 1.3.
Note: The Client Hello packet summary displayed TLSv1.2, while the server response identified TLSv1.3. TLS 1.3 uses a compatibility value in the legacy version field of the Client Hello.
5. Identifying TLS Fields
Command:
tshark -G fields | grep -E 'tls.handshake.extensions_server_name|tls.handshake.version'
Identified Fields
Field	Purpose
tls.handshake.extensions_server_name	Identifies the requested hostname
tls.handshake.version	Displays the legacy handshake version field


These fields help inspect TLS handshake information.
6. Extracting Server Name Indication (SNI)
Command:
sudo tshark -i any -f "tcp port 443" -Y "tls.handshake.extensions_server_name" -T fields -e tls.handshake.extensions_server_name
Output
example.com
Observation
Successfully extracted the requested hostname from the TLS Client Hello packet.

SNI allows a client to indicate the hostname it wants to connect to during the TLS handshake.

The hostname may be visible in a normal TLS handshake unless Encrypted Client Hello (ECH) is used.
7. Understanding Encrypted HTTPS Traffic
The packet capture displayed TLS Application Data.
Observations
- HTTPS uses TLS to protect application communication.
- Application data is encrypted during transmission.
- Packet captures normally do not reveal readable HTTP content without appropriate decryption information.
- Some network metadata may remain visible even when application data is encrypted.
8. Cybersecurity Relevance
TLS traffic analysis is useful for:
- Monitoring encrypted network connections.
- Identifying requested domain names when SNI is visible.
- Understanding secure web communication.
- Investigating suspicious network connections.
- Supporting network security monitoring.
- Assisting incident response investigations.
9. Conclusion
Successfully captured and analyzed HTTPS traffic using TShark.

Identified TCP connection establishment, TLS Client Hello, Server Hello, and encrypted Application Data.

Also extracted the SNI hostname example.com using a TShark display filter.

This practical improved my understanding of HTTPS communication, TLS handshakes, and encrypted network traffic analysis.
