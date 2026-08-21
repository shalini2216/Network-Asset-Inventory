# 🛡️ Secure Network Asset Inventory & System Information Report

> **Cyber Security & Ethical Hacking Internship — Task 1 Deliverable**  
> **Scan Timestamp:** `2026-08-21 06:50:57` | **Auditor:** `Security Analyst` | **Version:** `v1.0.0`

---

## 1. Executive Summary

| Property | Value |
| :--- | :--- |
| **Host Name** | `DESKTOP-1JAK3UT` |
| **FQDN** | `DESKTOP-1JAK3UT` |
| **Operating System** | **Windows 10** (64bit WindowsPE) |
| **Kernel / OS Version** | `10.0.19045` |
| **Primary IPv4 Address** | `10.42.66.245` |
| **Primary MAC Address** | `30:E3:7A:43:68:C1` |
| **Public IP Address** | `157.50.140.236` |
| **Default Gateway** | `fe80` |
| **DNS Servers** | `System Default` |
| **System Uptime** | `N/A` |

---

## 2. Hardware & Resource Specifications

- **CPU:** 4 Physical Cores / 4 Logical Threads (0.0% Load)
- **Memory:** N/A used / N/A total (0.0% utilization)
- **Swap Memory:** N/A used / N/A total (0.0% utilization)

### Storage Mounts & Volumes

| Mountpoint | Device | Filesystem | Total | Used | Free | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `C:\` | `Root / System Drive` | `Native` | N/A | N/A | N/A | **0.0%** |

---

## 3. Network Interface Adapters

| Interface | Status | IPv4 Address | Netmask | MAC Address | MTU | Sent / Received |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`Primary Adapter`** | 🟢 UP | `10.42.66.245` | `255.255.255.0` | `30:E3:7A:43:68:C1` | 1500 | 0 pkts / 0 pkts |

---

## 4. Security Baseline Recommendations

1. **Isolate Lab Interfaces:** Ensure virtualization network adapters intended for penetration testing are configured in **Host-Only** or **Internal Network** mode to avoid unintended outbound scanning.
2. **Close Unnecessary Listening Ports:** Inspect background services to reduce the attack surface.
3. **Continuous Inventory Management:** Regularly re-run this scanner to detect rogue adapters or unauthorized IP changes.
