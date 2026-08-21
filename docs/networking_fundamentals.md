# 🌐 Networking Fundamentals for Cybersecurity
**Cyber Security & Ethical Hacking Internship — Task 1 Reference**  
**Author:** Cyber Security Intern  

---

## 1. The OSI 7-Layer Reference Model

The Open Systems Interconnection (OSI) model provides a standardized framework describing how network communications flow from software applications on one machine across physical transmission media to another machine.

```
+---+----------------------+--------------------------+-----------------------+-------------------------+
| L#| OSI Layer Name       | Primary Function         | Protocol Data Unit    | Examples & Protocols    |
+---+----------------------+--------------------------+-----------------------+-------------------------+
| 7 | Application Layer    | User interface & network | Data                  | HTTP, HTTPS, SSH, DNS,  |
|   |                      | application services     |                       | FTP, SMTP, DHCP, SNMP   |
+---+----------------------+--------------------------+-----------------------+-------------------------+
| 6 | Presentation Layer   | Data formatting, syntax, | Data                  | TLS/SSL, ASCII, UTF-8,  |
|   |                      | encryption & compression |                       | JPEG, JSON, Base64      |
+---+----------------------+--------------------------+-----------------------+-------------------------+
| 5 | Session Layer        | Establishes, manages, &  | Data                  | NetBIOS, RPC, SOCKS,    |
|   |                      | terminates dialogues     |                       | Named Pipes             |
+---+----------------------+--------------------------+-----------------------+-------------------------+
| 4 | Transport Layer      | End-to-end reliability,  | Segment (TCP) /       | TCP (3-way handshake),  |
|   |                      | segmentation, flow/error | Datagram (UDP)        | UDP (connectionless)    |
+---+----------------------+--------------------------+-----------------------+-------------------------+
| 3 | Network Layer        | Logical addressing,      | Packet                | IPv4, IPv6, ICMP, IPsec,|
|   |                      | path selection & routing |                       | BGP, OSPF, ARP (L2/L3)  |
+---+----------------------+--------------------------+-----------------------+-------------------------+
| 2 | Data Link Layer      | Physical addressing      | Frame                 | Ethernet (802.3), WiFi  |
|   |                      | (MAC) & frame switching  |                       | (802.11), VLANs (802.1Q)|
+---+----------------------+--------------------------+-----------------------+-------------------------+
| 1 | Physical Layer       | Bitstream transmission   | Bits (1s & 0s)        | Copper CAT6, Fiber,     |
|   |                      | over physical medium     |                       | Radio Frequencies, Hubs |
+---+----------------------+--------------------------+-----------------------+-------------------------+
```

### Security Mapping across OSI Layers:
- **Layer 7:** Web Application Firewalls (WAF), API security gateways, SQL injection / XSS defense.
- **Layer 4:** Stateful inspection firewalls, port filtering, TCP SYN flood mitigation.
- **Layer 3:** IP routing firewalls, IPSec VPN tunnels, IP spoofing prevention.
- **Layer 2:** 802.1X Network Access Control (NAC), Port Security, Dynamic ARP Inspection (DAI), DHCP Snooping.

---

## 2. The TCP/IP 4-Layer Architecture & Data Encapsulation

While the OSI model is a theoretical 7-layer reference standard, the Internet functions on the practical **TCP/IP Protocol Suite** (4 Layers):

```
+--------------------------+
| 4. Application Layer     |  HTTP / SSH / DNS Data
+--------------------------+
            |  [Encapsulate with TCP/UDP Header: Src Port + Dst Port]
            v
+--------------------------+
| 3. Transport Layer       |  TCP Segment / UDP Datagram
+--------------------------+
            |  [Encapsulate with IP Header: Src IP + Dst IP + TTL]
            v
+--------------------------+
| 2. Internet Layer        |  IP Packet
+--------------------------+
            |  [Encapsulate with Ethernet Header: Src MAC + Dst MAC + FCS]
            v
+--------------------------+
| 1. Network Access Layer  |  Ethernet Frame -> Transmitted as Physical Bits
+--------------------------+
```

---

## 3. IPv4 Addressing, Subnetting & CIDR

An IPv4 address is a **32-bit binary number** represented as four decimal octets separated by dots (e.g., `192.168.1.50`).

### 3.1 RFC 1918 Private IP Address Ranges
Private IP addresses are reserved for internal local area networks and cannot be directly routed across the public Internet:

| Class | Private Network Range | Total Addresses | Default Subnet Mask | CIDR Prefix |
| :---: | :--- | :--- | :--- | :---: |
| **A** | `10.0.0.0` – `10.255.255.255` | 16,777,216 | `255.0.0.0` | `/8` |
| **B** | `172.16.0.0` – `172.31.255.255` | 1,048,576 | `255.240.0.0` | `/12` |
| **C** | `192.168.0.0` – `192.168.255.255` | 65,536 | `255.255.255.0` | `/16` (or `/24` subnets)|

### Special IPv4 Addresses:
- `127.0.0.1` (`127.0.0.0/8`): **Loopback address** — traffic never leaves the local host stack.
- `169.254.0.0/16`: **APIPA (Automatic Private IP Addressing)** — assigned when a DHCP client receives no response.
- `0.0.0.0`: Unspecified address or default route gateway.
- `255.255.255.255`: Local network limited broadcast address.

### 3.2 CIDR Subnetting Calculations
CIDR (Classless Inter-Domain Routing) specifies the number of bits allocated to the Network ID.

**Example: Analyzing Subnet `192.168.56.0/24`**
- Subnet Mask: `/24` = 24 consecutive 1s = `11111111.11111111.11111111.00000000` = `255.255.255.0`
- Host bits ($h$) = $32 - 24 = 8$ bits
- Total IP Addresses = $2^8 = 256$
- Usable Host Addresses = $2^h - 2 = 256 - 2 = 254$
- **Network ID (First IP):** `192.168.56.0` (Identifies the network)
- **First Usable Host:** `192.168.56.1`
- **Last Usable Host:** `192.168.56.254`
- **Broadcast Address (Last IP):** `192.168.56.255` (Reaches all hosts on the subnet)

---

## 4. Common Network Protocols & Port Reference Matrix

Ports (ranging from `0` to `65535`) enable operating systems to multiplex network traffic to appropriate application processes.

| Port | Protocol | Layer 4 | Description & Function | Security Considerations |
| :---: | :--- | :---: | :--- | :--- |
| **20, 21** | **FTP** | TCP | File Transfer Protocol | Transmits credentials in plaintext; replace with SFTP (SSH). |
| **22** | **SSH** | TCP | Secure Shell remote login | Encrypted terminal access; vulnerable to brute-force attacks. |
| **23** | **Telnet** | TCP | Legacy unencrypted terminal | Insecure plaintext communication; strictly deprecated. |
| **25** | **SMTP** | TCP | Simple Mail Transfer Protocol | Email routing; open relays enable spam and spoofing. |
| **53** | **DNS** | UDP/TCP| Domain Name System | Resolves hostnames to IPs; target for DNS poisoning / amplification. |
| **67, 68** | **DHCP** | UDP | Dynamic Host Configuration | Assigns IP leases; vulnerable to rogue DHCP servers and exhaustion. |
| **80** | **HTTP** | TCP | Hypertext Transfer Protocol | Unencrypted web traffic; subject to Man-in-the-Middle (MitM). |
| **110** | **POP3** | TCP | Post Office Protocol v3 | Email retrieval; plaintext unless POP3S (Port 995). |
| **123** | **NTP** | UDP | Network Time Protocol | Clock synchronization; target for UDP reflection DDoS attacks. |
| **143** | **IMAP** | TCP | Internet Message Access Protocol | Email syncing; plaintext unless IMAPS (Port 993). |
| **443** | **HTTPS** | TCP | HTTP over TLS/SSL | Encrypted web browsing; requires valid TLS certificates. |
| **445** | **SMB** | TCP | Server Message Block (Windows) | File sharing; target for EternalBlue / ransomware propagation. |
| **3389** | **RDP** | TCP | Remote Desktop Protocol | Windows GUI remote administration; target for brute-force attacks. |

---

## 5. Network Communication Workflows

### 5.1 The TCP 3-Way Handshake
Before any reliable data transmission occurs across TCP, client and server negotiate sequence numbers:

```
CLIENT                               SERVER
  |                                     |
  | -------- 1. SYN (Seq=x) ----------> | Client requests connection
  |                                     |
  | <------- 2. SYN-ACK (Seq=y, ------  | Server acknowledges & sends own SYN
  |                     Ack=x+1)        |
  |                                     |
  | -------- 3. ACK (Ack=y+1) --------> | Connection ESTABLISHED
  |                                     |
  | ====== DATA TRANSMISSION ========= |
```

### 5.2 The DHCP 4-Way DORA Process
When a virtual machine or host joins a network without a static IP, it obtains configuration via DORA:
1. **Discover (DHCPDISCOVER):** Client broadcasts `0.0.0.0:68 -> 255.255.255.255:67` looking for a DHCP server.
2. **Offer (DHCPOFFER):** DHCP server offers an available IP lease, subnet mask, and default gateway.
3. **Request (DHCPREQUEST):** Client accepts the offer and requests the lease.
4. **Acknowledge (DHCPACK):** Server confirms the reservation and issues the lease parameters.
