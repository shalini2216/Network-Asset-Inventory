# 🛡️ Secure Network Asset Inventory & System Information Report

> **Cyber Security & Ethical Hacking Internship — Task 1 Deliverable**  
> **Scan Timestamp:** `2026-08-21 06:54:36` | **Auditor:** `Security Analyst` | **Version:** `v1.0.0`

---

## 1. Executive Summary

| Property | Value |
| :--- | :--- |
| **Host Name** | `DESKTOP-1JAK3UT` |
| **FQDN** | `DESKTOP-1JAK3UT` |
| **Operating System** | **Windows 10** (64bit WindowsPE) |
| **Kernel / OS Version** | `10.0.19045` |
| **Primary IPv4 Address** | `10.42.66.245` |
| **Primary MAC Address** | `30-E3-7A-43-68-BD` |
| **Public IP Address** | `157.50.140.236` |
| **Default Gateway** | `fe80` |
| **DNS Servers** | `System Default` |
| **System Uptime** | `1 day, 7:54:15` |

---

## 2. Hardware & Resource Specifications

- **CPU:** 2 Physical Cores / 4 Logical Threads (20.4% Load)
- **Memory:** 6.64 GB used / 7.91 GB total (84.0% utilization)
- **Swap Memory:** 774.66 MB used / 3.00 GB total (25.2% utilization)

### Storage Mounts & Volumes

| Mountpoint | Device | Filesystem | Total | Used | Free | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `C:\` | `C:\` | `NTFS` | 111.15 GB | 58.34 GB | 52.81 GB | **52.5%** |
| `D:\` | `D:\` | `NTFS` | 111.79 GB | 96.59 MB | 111.69 GB | **0.1%** |

---

## 3. Network Interface Adapters

| Interface | Status | IPv4 Address | Netmask | MAC Address | MTU | Sent / Received |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`Ethernet`** | 🔴 DOWN | `169.254.186.227` | `255.255.0.0` | `EC-8E-B5-35-36-59` | 1500 | 0 pkts / 0 pkts |
| **`Ethernet 2`** | 🟢 UP | `192.168.56.1` | `255.255.255.0` | `0A-00-27-00-00-2D` | 1500 | 0 pkts / 0 pkts |
| **`Local Area Connection* 1`** | 🔴 DOWN | `169.254.173.117` | `255.255.0.0` | `30-E3-7A-43-68-BE` | 1500 | 0 pkts / 0 pkts |
| **`Local Area Connection* 2`** | 🔴 DOWN | `169.254.55.251` | `255.255.0.0` | `32-E3-7A-43-68-BD` | 1500 | 0 pkts / 0 pkts |
| **`Wi-Fi`** | 🟢 UP | `10.42.66.245` | `255.255.255.0` | `30-E3-7A-43-68-BD` | 1500 | 10,254 pkts / 19,871 pkts |
| **`Bluetooth Network Connection`** | 🔴 DOWN | `169.254.17.223` | `255.255.0.0` | `30-E3-7A-43-68-C1` | 1500 | 0 pkts / 0 pkts |
| **`Loopback Pseudo-Interface 1`** | 🟢 UP | `127.0.0.1` | `255.0.0.0` | `N/A` | 1500 | 0 pkts / 0 pkts |

---

## 4. Security Baseline Recommendations

1. **Isolate Lab Interfaces:** Ensure virtualization network adapters intended for penetration testing are configured in **Host-Only** or **Internal Network** mode to avoid unintended outbound scanning.
2. **Close Unnecessary Listening Ports:** Inspect background services to reduce the attack surface.
3. **Continuous Inventory Management:** Regularly re-run this scanner to detect rogue adapters or unauthorized IP changes.
