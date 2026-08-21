# 📊 Architecture & Conceptual Diagrams
**Cyber Security & Ethical Hacking Internship — Task 1 Deliverable**  
**Diagrams Included:** Lab Architecture, OSI Model, TCP/IP Communication Stack, Linux Hierarchy  

---

## 1. Cybersecurity Lab Architecture Diagram

```mermaid
graph TD
    subgraph HostSystem ["Host Operating System (Windows 11 / macOS / Linux)"]
        Hypervisor["Oracle VirtualBox 7.0 (Type-2 Hypervisor)"]
        HostAdapter["VirtualBox Host-Only Ethernet Adapter (192.168.56.1)"]
    end

    subgraph VirtualNetwork ["Isolated Lab Network (192.168.56.0/24)"]
        VBoxDHCP["VirtualBox DHCP Service (192.168.56.100 - .254)"]
    end

    subgraph KaliVM ["Kali Linux Workstation (Offensive Lab Node)"]
        KaliAdapter1["Adapter 1: NAT (10.0.2.15)"]
        KaliAdapter2["Adapter 2: Host-Only (192.168.56.101)"]
        Scanner["Secure Network Asset Scanner (Python 3)"]
    end

    subgraph TargetVMs ["Isolated Target Testing Environment"]
        Target1["Target 1: Ubuntu Linux Server (192.168.56.102)"]
        Target2["Target 2: Windows 10/11 Evaluation (192.168.56.103)"]
    end

    subgraph ExternalWAN ["External Network / Internet"]
        InternetGateway["Physical WiFi / Ethernet Router (NAT Gateway)"]
    end

    InternetGateway <--> KaliAdapter1
    Hypervisor --> KaliVM
    Hypervisor --> TargetVMs
    HostAdapter <--> VirtualNetwork
    KaliAdapter2 <--> VirtualNetwork
    Target1 <--> VirtualNetwork
    Target2 <--> VirtualNetwork
    KaliVM -. "Ethical Scanning & Asset Audit" .-> TargetVMs
```

---

## 2. The OSI 7-Layer Model vs. Security Controls

```mermaid
graph TD
    subgraph Layer7 ["Layer 7: Application"]
        P7["HTTP, HTTPS, SSH, DNS, FTP, SMTP"]
        S7["Security: WAF, API Security, Input Validation"]
    end

    subgraph Layer6 ["Layer 6: Presentation"]
        P6["TLS/SSL, ASCII, JSON, Base64"]
        S6["Security: TLS 1.3 Encryption, Certificate Pinning"]
    end

    subgraph Layer5 ["Layer 5: Session"]
        P5["RPC, NetBIOS, SOCKS"]
        S5["Security: Session Tokens, Timeout Enforcement"]
    end

    subgraph Layer4 ["Layer 4: Transport"]
        P4["TCP (Reliable), UDP (Datagram)"]
        S4["Security: Port Filtering, Stateful Firewall, SYN-Proxy"]
    end

    subgraph Layer3 ["Layer 3: Network"]
        P3["IPv4, IPv6, ICMP, IPsec, Routing"]
        S3["Security: IPsec VPN, Packet Filtering, Anti-Spoofing"]
    end

    subgraph Layer2 ["Layer 2: Data Link"]
        P2["Ethernet Frames, MAC Addresses, ARP, VLANs"]
        S2["Security: 802.1X NAC, DHCP Snooping, Dynamic ARP Insp."]
    end

    subgraph Layer1 ["Layer 1: Physical"]
        P1["Cables (CAT6, Fiber), WiFi Signals, Hubs"]
        S1["Security: Physical Access Controls, Tamper Seals, Locks"]
    end

    Layer7 --> Layer6 --> Layer5 --> Layer4 --> Layer3 --> Layer2 --> Layer1
```

---

## 3. TCP/IP Data Encapsulation & Flow

```mermaid
sequenceDiagram
    autonumber
    participant App as Application Layer (HTTP Data)
    participant Trans as Transport Layer (TCP Header)
    participant Net as Internet Layer (IP Header)
    participant Link as Network Access Layer (Ethernet Frame)
    participant Wire as Physical Transmission Medium

    App->>Trans: User Payload Data
    Note over Trans: Adds [Source Port: 54321, Dest Port: 80/443, Seq #]
    Trans->>Net: TCP Segment
    Note over Net: Adds [Source IP: 192.168.56.101, Dest IP: 192.168.56.102, TTL: 64]
    Net->>Link: IP Packet
    Note over Link: Adds [Source MAC, Dest MAC, EtherType, CRC Checksum]
    Link->>Wire: Transmits Ethernet Frame as Binary Bitstream (01011001...)
```

---

## 4. Linux Directory Hierarchy (FHS) Structure

```mermaid
graph TD
    Root["/ (Root Directory)"]
    
    Root --> bin["/bin (Essential Binaries: ls, cp, bash)"]
    Root --> sbin["/sbin (Admin Binaries: fdisk, iptables)"]
    Root --> etc["/etc (System Configs: passwd, hosts)"]
    Root --> home["/home (User Homes: /home/kali)"]
    Root --> rootDir["/root (Superuser Home)"]
    Root --> var["/var (Variable Data: /var/log/auth.log)"]
    Root --> usr["/usr (User Programs & Wordlists)"]
    Root --> tmp["/tmp (Temporary World-Writable Space)"]
    Root --> dev["/dev (Device Nodes: /dev/sda)"]
    Root --> proc["/proc (Kernel Virtual Process Metrics)"]
```
