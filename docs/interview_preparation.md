# 🎯 Internship Interview Preparation & Technical Q&A Guide
**Cyber Security & Ethical Hacking Internship — Task 1 Study Guide**  
**Author:** Cyber Security Intern  

---

## Section 1: Cybersecurity Fundamentals

### Q1: What is Cybersecurity, and what is its primary objective?
**Answer:**  
Cybersecurity is the practice of protecting computer systems, networks, devices, and data from unauthorized access, digital attacks, damage, or theft. Its primary objective is to maintain business continuity and protect information assets by upholding the **CIA Triad** (Confidentiality, Integrity, and Availability).

### Q2: What is the fundamental difference between Ethical Hacking and Malicious Hacking?
**Answer:**  
The primary distinction lies in **authorization, intent, and legality**:
- **Ethical Hackers (White Hat):** Possess explicit, written legal permission (Rules of Engagement) from the asset owner. Their goal is to identify vulnerabilities, assess security posture, and provide actionable remediation guidance before malicious actors exploit them.
- **Malicious Hackers (Black Hat):** Act without authorization for personal financial gain, espionage, extortion, or disruption, violating computer crime legislation (such as the CFAA in the US or the IT Act in India).

### Q3: Explain the CIA Triad with practical real-world examples.
**Answer:**  
- **Confidentiality:** Preventing unauthorized disclosure of information.  
  *Example:* Encrypting sensitive user passwords and credit card data using AES-256 and enforcing Multi-Factor Authentication.
- **Integrity:** Ensuring data remains accurate, complete, and untampered.  
  *Example:* Generating SHA-256 cryptographic checksums for downloaded software patches to verify they have not been modified by malware.
- **Availability:** Ensuring authorized users have reliable and timely access to resources.  
  *Example:* Deploying redundant load balancers and Cloudflare anti-DDoS protection to ensure an e-commerce website remains accessible during peak traffic.

### Q4: What is the difference between a Threat, a Vulnerability, and a Risk?
**Answer:**  
- **Vulnerability:** A flaw, weakness, or bug in software, hardware, or procedural controls (e.g., an unpatched Apache server).
- **Threat:** Any actor or event capable of exploiting a vulnerability to cause damage (e.g., a ransomware gang or malicious insider).
- **Risk:** The potential impact and likelihood of a threat successfully exploiting a vulnerability ($Risk = Threat \times Vulnerability \times Impact$).

---

## Section 2: Linux Administration

### Q5: Explain the Linux Filesystem Hierarchy (FHS). Why is `/etc` and `/var` important?
**Answer:**  
Linux organizes all directories into a unified tree starting at the root `/`.
- `/etc`: Contains system-wide configuration files (e.g., `/etc/passwd`, `/etc/resolv.conf`, `/etc/ssh/sshd_config`). Security analysts audit this directory for misconfigurations.
- `/var`: Contains variable data that changes dynamically during system operation, most notably `/var/log/`, which stores security and system audit logs (`auth.log`, `syslog`).

### Q6: How do Linux file permissions work in both symbolic and octal notation?
**Answer:**  
Permissions are divided into Owner (`u`), Group (`g`), and Others (`o`). Each entity has three rights: Read ($r=4$), Write ($w=2$), and Execute ($x=1$).
- A file with `chmod 754 script.sh` assigns:
  - Owner = $4 + 2 + 1 = 7$ (`rwx` - Full access)
  - Group = $4 + 0 + 1 = 5$ (`r-x` - Read & Execute)
  - Others = $4 + 0 + 0 = 4$ (`r--` - Read Only)

### Q7: What is the purpose of `sudo`, and why should security professionals avoid logging in directly as `root`?
**Answer:**  
`sudo` (Superuser Do) allows authorized users to execute commands with elevated root privileges while enforcing individual accountability. Direct root logins should be avoided because:
1. Every command executed by `root` bypasses standard permission checks, increasing the risk of accidental system damage.
2. `sudo` writes every executed command to `/var/log/auth.log` with the invoking username, preserving a clear forensic audit trail.

---

## Section 3: Networking Fundamentals

### Q8: Explain the OSI 7-Layer Model and how data travels through it.
**Answer:**  
The OSI model standardizes network communication across 7 layers:
1. **Application (L7):** HTTP, DNS, SSH (User application data).
2. **Presentation (L6):** TLS encryption, formatting.
3. **Session (L5):** Connection management.
4. **Transport (L4):** TCP/UDP (Segmentation, Ports).
5. **Network (L3):** IPv4/IPv6 (Packets, Logical IP addressing & Routing).
6. **Data Link (L2):** Ethernet (Frames, Physical MAC addresses & Switching).
7. **Physical (L1):** Physical bitstream transmission over copper, fiber, or radio.

Data flows down the stack during transmission through **encapsulation** (adding headers at each layer) and flows up the stack at the receiver through **decapsulation**.

### Q9: What is the difference between TCP and UDP?
**Answer:**  
- **TCP (Transmission Control Protocol):** Connection-oriented protocol that establishes a session via a 3-way handshake (`SYN`, `SYN-ACK`, `ACK`). It provides sequencing, error correction, and guaranteed delivery (used by HTTP/HTTPS, SSH, FTP).
- **UDP (User Datagram Protocol):** Connectionless, lightweight protocol that transmits datagrams without prior handshake or delivery acknowledgment. It prioritizes speed over reliability (used by DNS queries, DHCP, video streaming, VoIP).

### Q10: What is the difference between a Public IP and a Private IP address?
**Answer:**  
- **Private IP (RFC 1918):** Reserved for internal local area networks (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`). Private IPs cannot be routed across the public Internet and require NAT (Network Address Translation) to communicate externally.
- **Public IP:** Globally unique IP addresses assigned by IANA/ISPs, directly reachable and routable across the worldwide Internet.

### Q11: What are common default ports used by critical internet services?
**Answer:**  
- **Port 21:** FTP (File Transfer)
- **Port 22:** SSH (Secure Shell)
- **Port 23:** Telnet (Unencrypted Remote Shell)
- **Port 25:** SMTP (Mail Routing)
- **Port 53:** DNS (Domain Name Resolution)
- **Port 80:** HTTP (Web Traffic)
- **Port 443:** HTTPS (Encrypted Web Traffic via TLS)
- **Port 445:** SMB (Windows File Sharing)
- **Port 3389:** RDP (Windows Remote Desktop)

---

## Section 4: Virtualization & Lab Architecture

### Q12: What is a Virtual Machine, and why is virtualization critical for cybersecurity?
**Answer:**  
A Virtual Machine (VM) is an isolated software emulation of a physical computer operating with dedicated virtual CPU, memory, storage, and network adapters managed by a hypervisor. Virtualization is critical because:
1. It provides complete isolation, preventing security testing tools or malware from impacting host machines.
2. Hypervisor **snapshots** allow instantaneous rollback to a known clean baseline if a system is damaged during testing.
3. Multiple distinct operating systems (Kali Linux, Windows, Ubuntu) can run simultaneously on one physical host machine.

### Q13: What is the difference between NAT, Bridged, and Host-Only networking in VirtualBox?
**Answer:**  
- **NAT (Network Address Translation):** The VM shares the host IP for outbound access. The VM can access the Internet, but external systems cannot initiate connections to the VM.
- **Bridged Networking:** The VM binds directly to the physical network adapter, appearing as an independent physical device on the host LAN with its own local IP.
- **Host-Only Networking:** Creates an isolated internal virtual network accessible only to the host and VMs attached to that virtual switch, completely segregated from the physical LAN and Internet.

---

## Section 5: Project-Specific Architecture

### Q14: Describe the architecture and functionality of your Secure Network Asset Inventory application.
**Answer:**  
The Secure Network Asset Inventory Scanner is a modular Python 3 utility designed to collect, parse, and structure hardware and network asset data. Its architecture is separated into:
1. `core.py`: Collects OS kernel version, architecture, CPU load, memory utilization, and disk mountpoints using `psutil` with standard library fallbacks.
2. `network.py`: Resolves local/public IP, primary MAC, default gateway, DNS resolvers, active network interface statistics, and listening TCP/UDP ports.
3. `exporter.py`: Serializes gathered data into multiple standardized formats: TXT (ASCII tables), JSON (structured automation schema), CSV (spreadsheet interface metrics), Markdown (GitHub documentation), and HTML (responsive dark-mode security dashboard).
4. `cli.py` & `main.py`: Provides both an interactive terminal menu with ANSI color formatting and headless command-line flags (`--all`, `--export`, `--output`).

### Q15: How would you expand this utility to inventory multiple remote systems across an enterprise network?
**Answer:**  
To scale this application across an enterprise:
1. Implement an **agentless remote auditing engine** using Python libraries such as `Paramiko` (SSH for Linux servers) and `pypsrp` / `WinRM` (for Windows Active Directory endpoints).
2. Integrate an active subnet sweep module using `Scapy` to perform ARP/ICMP discovery across CIDR blocks.
3. Centralize data ingestion by sending JSON inventory payloads via an authenticated REST API to an Elasticsearch or PostgreSQL database visualized through a Grafana dashboard.
