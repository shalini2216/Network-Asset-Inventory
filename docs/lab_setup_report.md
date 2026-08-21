# 🧪 Cybersecurity Laboratory Setup & Architecture Report
**Cyber Security & Ethical Hacking Internship — Task 1 Deliverable**  
**Document Classification:** Internal Technical Lab Report  
**Author:** Cyber Security Intern  
**Date:** August 2026 | **Version:** 1.0.0  

---

## 1. Executive Summary & Objective

In cybersecurity and ethical hacking, practitioners must adhere to a strict legal and operational standard: **no security testing may ever be conducted on unauthorized production networks or third-party infrastructure**. To explore penetration testing, vulnerability assessments, malware analysis, and network packet analysis safely, building an **isolated virtualization laboratory** is an absolute prerequisite.

This report documents the end-to-end architecture, configuration, networking topology, and hardening of a private cybersecurity testing lab built on Oracle VirtualBox. The lab hosts an offensive distribution (**Kali Linux**) alongside target virtual machines (e.g., Ubuntu Server / Windows Evaluation) within segregated virtual network segments.

```
+-------------------------------------------------------------------------+
|                              HOST MACHINE                               |
|        (Windows 10/11 / macOS / Linux Host OS - Minimum 16GB RAM)       |
+-------------------------------------------------------------------------+
                                     |
               +-------------------------------------------+
               |  Oracle VirtualBox Hypervisor (Type-2)    |
               +-------------------------------------------+
                     /                                   \
    +--------------------------------+   +--------------------------------+
    |   NAT Adapter (Adapter 1)      |   | Host-Only / Internal (Adapt 2) |
    |   Outbound Internet Updates    |   | Isolated Pentest Lab Network   |
    |   (10.0.2.15 / Gateway .2)     |   | (192.168.56.0/24 Subnet)       |
    +--------------------------------+   +--------------------------------+
                     |                                   |
                     v                                   v
    +--------------------------------+   +--------------------------------+
    |       KALI LINUX 2024.x        |===|   TARGET VIRTUAL MACHINES      |
    |    (Offensive Security VM)     |   |   (Ubuntu / Metasploitable /   |
    |   4096 MB RAM, 2 vCPUs, 40GB   |   |    Windows 10 Evaluation)      |
    +--------------------------------+   +--------------------------------+
```

---

## 2. Hardware & Virtualization Prerequisites

To sustain multiple concurrent virtual machines with optimal performance and stability, the host system was configured to meet the following baseline:

| Parameter | Minimum Requirement | Recommended Specification | Lab Setup Utilized |
| :--- | :--- | :--- | :--- |
| **Host Operating System** | Windows 10/11 64-bit | Windows 11 64-bit / Linux | Windows 64-bit Host |
| **CPU Architecture** | 64-bit x86 with VT-x / AMD-V | Multi-core (8+ Cores) | Intel/AMD Multi-Core |
| **System Memory (RAM)** | 8 GB | 16 GB - 32 GB | 16 GB Allocated Host |
| **Free Storage Space** | 80 GB SSD | 150 GB NVMe SSD | 100+ GB Solid State |
| **Hypervisor** | Oracle VirtualBox 7.0+ | Oracle VirtualBox 7.0+ with Ext Pack | Oracle VirtualBox 7.0 |

> **Crucial BIOS/UEFI Requirement:**  
> Hardware-assisted virtualization (**Intel VT-x** or **AMD-V**) must be enabled in the host motherboard BIOS/UEFI firmware settings. Without hardware virtualization, 64-bit guest operating systems cannot execute hypervisor instruction translation.

---

## 3. Step-by-Step Hypervisor Installation

### Step 3.1: Installing Oracle VirtualBox & Extension Pack
1. Downloaded the official installer package for Oracle VM VirtualBox 7.0+ from `https://www.virtualbox.org/`.
2. Executed the installer with administrative privileges, enabling all virtual network drivers (VirtualBox Host-Only Ethernet Adapter, Bridged Networking NDIS6 driver).
3. Downloaded and installed the **Oracle VM VirtualBox Extension Pack** matching the exact build version. The extension pack provides:
   - Support for virtual USB 2.0 / USB 3.0 controller devices.
   - VirtualBox Remote Desktop Protocol (VRDP).
   - Host webcam passthrough.
   - AES-256 disk image encryption.
   - NVMe storage controller emulation.

---

## 4. Kali Linux Virtual Machine Provisioning

Kali Linux serves as the central security assessment workstation, pre-loaded with over 600 specialized tools for penetration testing, network sniffing, and reverse engineering.

### Step 4.1: Virtual Machine Sizing & Specifications
The Kali Linux VM was provisioned with the following parameters:
- **VM Name:** `Kali-Linux-Lab-Primary`
- **Guest OS Type:** Linux / Debian (64-bit)
- **Base Memory (RAM):** `4096 MB` (4 GB) — sufficient for smooth XFCE desktop rendering and concurrent background scans.
- **Processors (vCPUs):** `2 Cores` with 100% execution cap.
- **Storage Controller:** SATA Controller with AHCI.
- **Virtual Disk:** `40.00 GB` dynamically allocated VDI (VirtualBox Disk Image).
- **Video Memory:** `128 MB` with 3D Graphics Acceleration enabled.

### Step 4.2: Operating System Installation Workflow
1. Mounted the official Kali Linux Live/Installer ISO image to the VM virtual optical drive.
2. Selected **Graphical Install** from the GRUB boot menu.
3. Configured language (`English`), location (`United States`), and keyboard layout (`American English`).
4. Set hostname: `kali-lab` and domain name: `localdomain`.
5. Created non-root administrative user account (`kali`) with strong authentication credentials.
6. Selected **Guided - use entire disk** for automatic partition layout (`/` root, `/home`, and `swap`).
7. Selected default desktop environment (**XFCE**) with standard top-10 security tool meta-packages.
8. Installed the GRUB bootloader to the primary master boot record `/dev/sda`.

---

## 5. Virtual Network Topology & Isolation Configuration

A fundamental principle of ethical hacking labs is **network containment**. Testing tools (e.g., active vulnerability scans, ARP spoofing, packet injectors) must never bleed into the physical home or corporate LAN.

```
                      +-----------------------------+
                      | Physical Router / WiFi LAN  |
                      |       (192.168.1.0/24)      |
                      +-----------------------------+
                                     |
                          [ PHYSICAL FIREWALL ]
                                     |
                      +-----------------------------+
                      |   Host Operating System     |
                      +-----------------------------+
                         /                       \
    [ NAT Engine (VirtualBox) ]           [ VirtualBox Host-Only Adapter ]
    - Subnet: 10.0.2.0/24                 - Subnet: 192.168.56.0/24
    - Kali Adapter 1                      - Kali Adapter 2 & Target VMs
    - Internet ONLY (Outbound)            - ISOLATED PENTEST TRAFFIC ONLY
```

### 5.1 Dual-Adapter Configuration on Kali Linux
To achieve both safe Internet access for package updates and complete isolation for security testing, **dual virtual network adapters** were configured:

1. **Adapter 1: NAT (Network Address Translation)**
   - **Purpose:** Enables outbound internet connectivity for security updates, Python library installation, and security feeds without exposing the VM to incoming external connections.
   - **Assigned IP Range:** `10.0.2.15/24` (Default VirtualBox Gateway: `10.0.2.2`).

2. **Adapter 2: Host-Only Network (`vboxnet0` / `VirtualBox Host-Only Ethernet Adapter`)**
   - **Purpose:** Creates an isolated private subnet connecting only the Kali VM, the Host, and target lab VMs.
   - **Subnet Configuration:** `192.168.56.0/24` (DHCP Server: `192.168.56.100 - 192.168.56.254`).
   - **Promiscuous Mode:** Configured to **Allow All** to allow Wireshark and network scanners to capture all inter-VM traffic.

### 5.2 Network Mode Comparison Matrix

| VirtualBox Network Mode | VM to Internet | VM to Host | Host to VM | VM to VM (Same Net) | Best Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **NAT** | Yes (Outbound) | No | Port Fwd Only | No | General updates |
| **NAT Network** | Yes (Outbound) | No | Port Fwd Only | Yes | Multi-VM cloud simulation |
| **Bridged Adapter** | Yes (Direct) | Yes | Yes | Yes (on LAN) | Direct server hosting (**Caution**) |
| **Internal Network** | No | No | No | Yes (VMs only) | Extreme malware containment |
| **Host-Only Network** | No | Yes | Yes | Yes | **Recommended Pentest Lab** |

---

## 6. Post-Installation Hardening & Environment Setup

Following the initial boot of Kali Linux, the following system setup operations were conducted:

### Step 6.1: Installing VirtualBox Guest Additions
Guest Additions enhance graphical performance, enable dynamic display resizing, shared clipboard (bidirectional), and seamless mouse integration:
```bash
sudo apt update
sudo apt install -y build-essential dkms linux-headers-$(uname -r)
sudo mount /dev/cdrom /media/cdrom
sudo /media/cdrom/VBoxLinuxAdditions.run
sudo reboot
```

### Step 6.2: System Package Updates & Essential Security Libraries
```bash
sudo apt update && sudo apt dist-upgrade -y
sudo apt install -y git curl wget python3 python3-pip python3-venv \
                    net-tools iproute2 traceroute nmap wireshark tcpdump
```

### Step 6.3: Python 3 Environment Setup for Custom Security Utilities
Configured a dedicated virtual environment for Python-based security scripts to avoid Debian system package management (`PEP 668`) conflicts:
```bash
mkdir -p ~/cybersec_tools
cd ~/cybersec_tools
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools psutil tabulate colorama
```

---

## 7. Virtual Machine Snapshot & Baseline Strategy

Snapshots allow instant recovery to a clean state if a system is compromised, misconfigured, or corrupted during an exploit attempt.

```
[ Base Installation Snapshot ]  <-- Clean OS install + Guest Additions
          |
          v
[ Post-Update & Tools Baseline ] <-- Python venv + Security tools configured
          |
    +-----+-----+
    |           |
    v           v
[ Pre-Scan ]  [ Pre-Exploit Test ] <-- Revert here if exploit destabilizes VM
```

### Snapshot Hierarchy Created:
1. **`01_Clean_OS_Install`**: Taken immediately after OS installation before any custom software installation.
2. **`02_Post_Config_Baseline`**: Taken after installing updates, Guest Additions, Python 3 libraries, and IDE tools.
3. **`03_Pre_Engagement_State`**: Active working baseline before initiating live asset scans or network traffic simulations.

---

## 8. Common Virtualization Issues & Troubleshooting Matrix

| Issue Encountered | Root Cause | Technical Resolution |
| :--- | :--- | :--- |
| **VT-x / AMD-V is not available** | Virtualization disabled in host BIOS or Windows Hyper-V conflict. | Enabled `Intel Virtualization Technology` in BIOS; executed `bcdedit /set hypervisorlaunchtype off` on Windows host. |
| **Kali VM Display Resolution Locked to 800x600** | Missing Guest Additions kernel video driver. | Installed `linux-headers-$(uname -r)` and rebuilt Guest Additions via `VBoxLinuxAdditions.run`. |
| **No Internet Access inside VM** | Adapter 1 misconfigured or DNS resolution failing. | Verified Adapter 1 is set to **NAT**; verified `/etc/resolv.conf` contains `nameserver 1.1.1.1` or `8.8.8.8`. |
| **VM cannot communicate with Target Machine** | Both VMs on separate subnets or host firewall blocking traffic. | Set Adapter 2 on both VMs to **Host-Only Network** with identical network name (`vboxnet0`). |
| **Permission Denied on Network Sockets** | Raw socket binding and interface enumeration require root. | Executed Python scanner utility with `sudo python3 main.py`. |

---

## 9. Conclusion & Lab Verification

The completed cybersecurity testing laboratory satisfies all requirements for isolated, ethical, and legal security research. Dual-adapter networking ensures the host operating system and physical network are fully protected from lab traffic, while snapshots provide instant rollback capability. The environment is fully primed for network asset inventory scanning, vulnerability analysis, and penetration testing workflows.
