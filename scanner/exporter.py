"""
Multi-Format Report Exporter Module
Generates structured security asset reports in Plaintext (TXT), JSON, CSV, Markdown, and HTML formats.
"""

import os
import csv
import json
from datetime import datetime
from typing import Dict, Any

from .logger import get_logger

logger = get_logger()

def _ensure_dir(filepath: str):
    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)

def export_to_json(data: Dict[str, Any], filepath: str) -> str:
    """Exports inventory data to structured JSON file."""
    _ensure_dir(filepath)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    logger.info(f"JSON report saved: {filepath}")
    return filepath

def export_to_txt(data: Dict[str, Any], filepath: str) -> str:
    """Exports inventory data to formatted, human-readable plain text file."""
    _ensure_dir(filepath)
    os_info = data.get("system", {}).get("os_info", {})
    cpu_info = data.get("system", {}).get("cpu_info", {})
    mem_info = data.get("system", {}).get("memory_info", {})
    net_info = data.get("network", {})
    disks = data.get("system", {}).get("disk_info", [])
    interfaces = net_info.get("interfaces", [])

    lines = []
    lines.append("=" * 80)
    lines.append("        SECURE NETWORK ASSET INVENTORY & SYSTEM INFORMATION REPORT")
    lines.append("        Cyber Security & Ethical Hacking Internship - Task 1")
    lines.append("=" * 80)
    lines.append(f"Generated On  : {data.get('metadata', {}).get('scan_timestamp', 'N/A')}")
    lines.append(f"Scanner Ver   : {data.get('metadata', {}).get('version', '1.0.0')}")
    lines.append(f"Auditor       : {data.get('metadata', {}).get('auditor', 'Security Analyst')}")
    lines.append("-" * 80)
    lines.append("")

    lines.append("[1] HOST & OPERATING SYSTEM INFORMATION")
    lines.append("-" * 40)
    lines.append(f"Hostname         : {net_info.get('hostname', 'N/A')}")
    lines.append(f"FQDN             : {net_info.get('fqdn', 'N/A')}")
    lines.append(f"OS Distribution  : {os_info.get('distribution', 'N/A')}")
    lines.append(f"OS Version       : {os_info.get('version', 'N/A')}")
    lines.append(f"Architecture     : {os_info.get('architecture', 'N/A')} ({os_info.get('machine', 'N/A')})")
    lines.append(f"Processor        : {os_info.get('processor', 'N/A')}")
    lines.append(f"System Uptime    : {os_info.get('uptime', 'N/A')} (Boot: {os_info.get('boot_time', 'N/A')})")
    lines.append(f"Python Runtime   : {os_info.get('python_version', 'N/A')} ({os_info.get('python_executable', 'N/A')})")
    lines.append("")

    lines.append("[2] HARDWARE & RESOURCE METRICS")
    lines.append("-" * 40)
    lines.append(f"CPU Physical / Logical Cores : {cpu_info.get('physical_cores', 'N/A')} / {cpu_info.get('logical_cores', 'N/A')}")
    lines.append(f"CPU Utilization Total        : {cpu_info.get('total_utilization_percent', 0)}%")
    lines.append(f"RAM Total / Available / Used : {mem_info.get('ram_total', 'N/A')} / {mem_info.get('ram_available', 'N/A')} / {mem_info.get('ram_used', 'N/A')} ({mem_info.get('ram_percent', 0)}% used)")
    lines.append(f"Swap Total / Used            : {mem_info.get('swap_total', 'N/A')} / {mem_info.get('swap_used', 'N/A')} ({mem_info.get('swap_percent', 0)}% used)")
    lines.append("")

    lines.append("[3] STORAGE PARTITIONS")
    lines.append("-" * 80)
    lines.append(f"{'Mountpoint':<25} {'Device':<20} {'FSType':<10} {'Total':<10} {'Used':<10} {'Usage%':<8}")
    lines.append("-" * 80)
    for d in disks:
        lines.append(f"{d.get('mountpoint', 'N/A')[:24]:<25} {d.get('device', 'N/A')[:19]:<20} {d.get('fstype', 'N/A')[:9]:<10} {d.get('total', 'N/A'):<10} {d.get('used', 'N/A'):<10} {d.get('percent', 0)}%")
    lines.append("")

    lines.append("[4] NETWORK ASSET SUMMARY")
    lines.append("-" * 40)
    lines.append(f"Primary IPv4 Address  : {net_info.get('local_ipv4', 'N/A')}")
    lines.append(f"Primary MAC Address   : {net_info.get('primary_mac', 'N/A')}")
    lines.append(f"Public IP Address     : {net_info.get('public_ip', 'N/A')}")
    lines.append(f"Default Gateway       : {net_info.get('default_gateway', 'N/A')}")
    lines.append(f"DNS Server(s)         : {', '.join(net_info.get('dns_servers', []))}")
    lines.append("")

    lines.append("[5] ACTIVE NETWORK INTERFACES")
    lines.append("-" * 80)
    lines.append(f"{'Interface':<18} {'Status':<8} {'IPv4 Address':<18} {'Netmask':<16} {'MAC Address':<18}")
    lines.append("-" * 80)
    for iface in interfaces:
        status = "UP" if iface.get("is_up") else "DOWN"
        lines.append(f"{iface.get('interface_name', 'N/A')[:17]:<18} {status:<8} {iface.get('ipv4_address', 'N/A')[:17]:<18} {iface.get('netmask', 'N/A')[:15]:<16} {iface.get('mac_address', 'N/A')[:17]:<18}")
    lines.append("=" * 80)
    lines.append("End of Security Asset Inventory Report.")
    lines.append("=" * 80)

    report_text = "\n".join(lines)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(report_text)
    logger.info(f"TXT report saved: {filepath}")
    return filepath

def export_to_csv(data: Dict[str, Any], filepath: str) -> str:
    """Exports network interfaces and asset metadata to CSV."""
    _ensure_dir(filepath)
    interfaces = data.get("network", {}).get("interfaces", [])
    hostname = data.get("network", {}).get("hostname", "N/A")
    os_dist = data.get("system", {}).get("os_info", {}).get("distribution", "N/A")
    scan_time = data.get("metadata", {}).get("scan_timestamp", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    fieldnames = [
        "ScanTimestamp", "Hostname", "OS_Distribution", "InterfaceName", "Status",
        "Speed_Mbps", "MTU", "MAC_Address", "IPv4_Address", "Netmask", "Broadcast",
        "Bytes_Sent", "Bytes_Recv", "Packets_Sent", "Packets_Recv"
    ]

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for iface in interfaces:
            writer.writerow({
                "ScanTimestamp": scan_time,
                "Hostname": hostname,
                "OS_Distribution": os_dist,
                "InterfaceName": iface.get("interface_name", "N/A"),
                "Status": "UP" if iface.get("is_up") else "DOWN",
                "Speed_Mbps": iface.get("speed_mbps", 0),
                "MTU": iface.get("mtu", 1500),
                "MAC_Address": iface.get("mac_address", "N/A"),
                "IPv4_Address": iface.get("ipv4_address", "N/A"),
                "Netmask": iface.get("netmask", "N/A"),
                "Broadcast": iface.get("broadcast", "N/A"),
                "Bytes_Sent": iface.get("bytes_sent", 0),
                "Bytes_Recv": iface.get("bytes_recv", 0),
                "Packets_Sent": iface.get("packets_sent", 0),
                "Packets_Recv": iface.get("packets_recv", 0)
            })
    logger.info(f"CSV report saved: {filepath}")
    return filepath

def export_to_markdown(data: Dict[str, Any], filepath: str) -> str:
    """Exports structured executive summary and inventory table in GitHub-Flavored Markdown."""
    _ensure_dir(filepath)
    os_info = data.get("system", {}).get("os_info", {})
    cpu_info = data.get("system", {}).get("cpu_info", {})
    mem_info = data.get("system", {}).get("memory_info", {})
    net_info = data.get("network", {})
    disks = data.get("system", {}).get("disk_info", [])
    interfaces = net_info.get("interfaces", [])

    md = []
    md.append("# 🛡️ Secure Network Asset Inventory & System Information Report")
    md.append("")
    md.append("> **Cyber Security & Ethical Hacking Internship — Task 1 Deliverable**  ")
    md.append(f"> **Scan Timestamp:** `{data.get('metadata', {}).get('scan_timestamp', 'N/A')}` | **Auditor:** `Security Analyst` | **Version:** `v1.0.0`")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 1. Executive Summary")
    md.append("")
    md.append("| Property | Value |")
    md.append("| :--- | :--- |")
    md.append(f"| **Host Name** | `{net_info.get('hostname', 'N/A')}` |")
    md.append(f"| **FQDN** | `{net_info.get('fqdn', 'N/A')}` |")
    md.append(f"| **Operating System** | **{os_info.get('distribution', 'N/A')}** ({os_info.get('architecture', 'N/A')}) |")
    md.append(f"| **Kernel / OS Version** | `{os_info.get('version', 'N/A')}` |")
    md.append(f"| **Primary IPv4 Address** | `{net_info.get('local_ipv4', 'N/A')}` |")
    md.append(f"| **Primary MAC Address** | `{net_info.get('primary_mac', 'N/A')}` |")
    md.append(f"| **Public IP Address** | `{net_info.get('public_ip', 'N/A')}` |")
    md.append(f"| **Default Gateway** | `{net_info.get('default_gateway', 'N/A')}` |")
    md.append(f"| **DNS Servers** | `{', '.join(net_info.get('dns_servers', []))}` |")
    md.append(f"| **System Uptime** | `{os_info.get('uptime', 'N/A')}` |")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 2. Hardware & Resource Specifications")
    md.append("")
    md.append(f"- **CPU:** {cpu_info.get('physical_cores', 1)} Physical Cores / {cpu_info.get('logical_cores', 1)} Logical Threads ({cpu_info.get('total_utilization_percent', 0)}% Load)")
    md.append(f"- **Memory:** {mem_info.get('ram_used', 'N/A')} used / {mem_info.get('ram_total', 'N/A')} total ({mem_info.get('ram_percent', 0)}% utilization)")
    md.append(f"- **Swap Memory:** {mem_info.get('swap_used', 'N/A')} used / {mem_info.get('swap_total', 'N/A')} total ({mem_info.get('swap_percent', 0)}% utilization)")
    md.append("")
    md.append("### Storage Mounts & Volumes")
    md.append("")
    md.append("| Mountpoint | Device | Filesystem | Total | Used | Free | Usage |")
    md.append("| :--- | :--- | :--- | :--- | :--- | :--- | :--- |")
    for d in disks:
        md.append(f"| `{d.get('mountpoint', 'N/A')}` | `{d.get('device', 'N/A')}` | `{d.get('fstype', 'N/A')}` | {d.get('total', 'N/A')} | {d.get('used', 'N/A')} | {d.get('free', 'N/A')} | **{d.get('percent', 0)}%** |")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 3. Network Interface Adapters")
    md.append("")
    md.append("| Interface | Status | IPv4 Address | Netmask | MAC Address | MTU | Sent / Received |")
    md.append("| :--- | :--- | :--- | :--- | :--- | :--- | :--- |")
    for iface in interfaces:
        status_badge = "🟢 UP" if iface.get("is_up") else "🔴 DOWN"
        traffic = f"{iface.get('packets_sent', 0):,} pkts / {iface.get('packets_recv', 0):,} pkts"
        md.append(f"| **`{iface.get('interface_name', 'N/A')}`** | {status_badge} | `{iface.get('ipv4_address', 'N/A')}` | `{iface.get('netmask', 'N/A')}` | `{iface.get('mac_address', 'N/A')}` | {iface.get('mtu', 1500)} | {traffic} |")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 4. Security Baseline Recommendations")
    md.append("")
    md.append("1. **Isolate Lab Interfaces:** Ensure virtualization network adapters intended for penetration testing are configured in **Host-Only** or **Internal Network** mode to avoid unintended outbound scanning.")
    md.append("2. **Close Unnecessary Listening Ports:** Inspect background services to reduce the attack surface.")
    md.append("3. **Continuous Inventory Management:** Regularly re-run this scanner to detect rogue adapters or unauthorized IP changes.")
    md.append("")

    report_md = "\n".join(md)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(report_md)
    logger.info(f"Markdown report saved: {filepath}")
    return filepath

def export_to_html(data: Dict[str, Any], filepath: str) -> str:
    """Exports interactive, dark-mode cybersecurity dashboard HTML report."""
    _ensure_dir(filepath)
    os_info = data.get("system", {}).get("os_info", {})
    cpu_info = data.get("system", {}).get("cpu_info", {})
    mem_info = data.get("system", {}).get("memory_info", {})
    net_info = data.get("network", {})
    disks = data.get("system", {}).get("disk_info", [])
    interfaces = net_info.get("interfaces", [])

    html_parts = []
    html_parts.append('''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CyberSec Asset Inventory Report - ''' + str(net_info.get("hostname", "Host")) + '''</title>
    <style>
        :root {
            --bg-color: #0b0f19;
            --card-bg: #151d30;
            --card-border: #23304d;
            --text-main: #e2e8f0;
            --text-muted: #94a3b8;
            --accent-cyan: #06b6d4;
            --accent-green: #10b981;
            --accent-red: #ef4444;
            --accent-purple: #8b5cf6;
            --code-bg: #030712;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Roboto, Helvetica, sans-serif; }
        body { background-color: var(--bg-color); color: var(--text-main); padding: 30px 20px; line-height: 1.6; }
        .container { max-width: 1200px; margin: 0 auto; }
        header { border-bottom: 2px solid var(--card-border); padding-bottom: 20px; margin-bottom: 30px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 15px; }
        .brand h1 { color: #ffffff; font-size: 26px; display: flex; align-items: center; gap: 10px; }
        .brand h1 span { color: var(--accent-cyan); }
        .badge-tag { background: rgba(6, 182, 212, 0.15); color: var(--accent-cyan); border: 1px solid var(--accent-cyan); padding: 4px 12px; border-radius: 999px; font-size: 13px; font-weight: bold; }
        .meta { color: var(--text-muted); font-size: 14px; text-align: right; }
        
        .grid-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px; margin-bottom: 30px; }
        .card { background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 12px; padding: 20px; box-shadow: 0 4px 12px rgba(0,0,0,0.3); }
        .card h3 { color: var(--text-muted); font-size: 13px; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px; }
        .card .value { font-size: 20px; font-weight: 700; color: #ffffff; }
        .card .sub { color: var(--accent-cyan); font-size: 13px; margin-top: 5px; }

        .section { background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 12px; padding: 25px; margin-bottom: 30px; }
        .section h2 { font-size: 18px; margin-bottom: 18px; color: #ffffff; border-left: 4px solid var(--accent-cyan); padding-left: 10px; }

        table { width: 100%; border-collapse: collapse; margin-top: 10px; text-align: left; }
        th, td { padding: 12px 16px; border-bottom: 1px solid var(--card-border); font-size: 14px; }
        th { background: rgba(0,0,0,0.25); color: var(--text-muted); font-weight: 600; text-transform: uppercase; font-size: 12px; }
        tr:hover { background: rgba(255,255,255,0.02); }
        .code { font-family: 'Consolas', monospace; background: var(--code-bg); padding: 2px 6px; border-radius: 4px; color: #38bdf8; font-size: 13px; }
        .status-up { color: var(--accent-green); font-weight: bold; }
        .status-down { color: var(--accent-red); font-weight: bold; }
        .footer { text-align: center; color: var(--text-muted); font-size: 13px; margin-top: 40px; }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <div class="brand">
                <h1>🛡️ <span>NetAsset</span> Scanner</h1>
                <p style="color: var(--text-muted); font-size: 14px;">Cyber Security & Ethical Hacking Internship — Task 1 Audit</p>
            </div>
            <div class="meta">
                <span class="badge-tag">Report Verified</span>
                <p style="margin-top: 5px;">Scan Time: <strong>''' + str(data.get("metadata", {}).get("scan_timestamp", "N/A")) + '''</strong></p>
            </div>
        </header>

        <div class="grid-cards">
            <div class="card">
                <h3>Host Machine</h3>
                <div class="value">''' + str(net_info.get("hostname", "N/A")) + '''</div>
                <div class="sub">''' + str(os_info.get("distribution", "N/A")) + '''</div>
            </div>
            <div class="card">
                <h3>Primary Local IP</h3>
                <div class="value code">''' + str(net_info.get("local_ipv4", "N/A")) + '''</div>
                <div class="sub">MAC: ''' + str(net_info.get("primary_mac", "N/A")) + '''</div>
            </div>
            <div class="card">
                <h3>CPU & Architecture</h3>
                <div class="value">''' + str(cpu_info.get("physical_cores", 1)) + ''' Cores (''' + str(cpu_info.get("total_utilization_percent", 0)) + '''% Load)</div>
                <div class="sub">''' + str(os_info.get("architecture", "N/A")) + '''</div>
            </div>
            <div class="card">
                <h3>RAM Usage</h3>
                <div class="value">''' + str(mem_info.get("ram_percent", 0)) + '''%</div>
                <div class="sub">''' + str(mem_info.get("ram_used", "N/A")) + ''' / ''' + str(mem_info.get("ram_total", "N/A")) + '''</div>
            </div>
        </div>

        <div class="section">
            <h2>Network Interface Adapters</h2>
            <table>
                <thead>
                    <tr>
                        <th>Interface</th>
                        <th>Status</th>
                        <th>IPv4 Address</th>
                        <th>Netmask</th>
                        <th>MAC Address</th>
                        <th>MTU</th>
                        <th>Traffic (Packets S/R)</th>
                    </tr>
                </thead>
                <tbody>''')

    for iface in interfaces:
        st_cls = "status-up" if iface.get("is_up") else "status-down"
        st_lbl = "UP" if iface.get("is_up") else "DOWN"
        html_parts.append(f"""
                    <tr>
                        <td><strong>{iface.get('interface_name', 'N/A')}</strong></td>
                        <td><span class="{st_cls}">● {st_lbl}</span></td>
                        <td><span class="code">{iface.get('ipv4_address', 'N/A')}</span></td>
                        <td>{iface.get('netmask', 'N/A')}</td>
                        <td><span class="code">{iface.get('mac_address', 'N/A')}</span></td>
                        <td>{iface.get('mtu', 1500)}</td>
                        <td>{iface.get('packets_sent', 0):,} / {iface.get('packets_recv', 0):,}</td>
                    </tr>""")

    html_parts.append('''
                </tbody>
            </table>
        </div>

        <div class="section">
            <h2>Storage Partitions</h2>
            <table>
                <thead>
                    <tr>
                        <th>Mountpoint</th>
                        <th>Device</th>
                        <th>Type</th>
                        <th>Total</th>
                        <th>Used</th>
                        <th>Free</th>
                        <th>Usage</th>
                    </tr>
                </thead>
                <tbody>''')

    for d in disks:
        html_parts.append(f"""
                    <tr>
                        <td><strong>{d.get('mountpoint', 'N/A')}</strong></td>
                        <td>{d.get('device', 'N/A')}</td>
                        <td>{d.get('fstype', 'N/A')}</td>
                        <td>{d.get('total', 'N/A')}</td>
                        <td>{d.get('used', 'N/A')}</td>
                        <td>{d.get('free', 'N/A')}</td>
                        <td><strong>{d.get('percent', 0)}%</strong></td>
                    </tr>""")

    html_parts.append('''
                </tbody>
            </table>
        </div>

        <div class="footer">
            <p>Generated by Secure Network Asset Inventory Scanner v1.0.0 &bull; Cyber Security & Ethical Hacking Internship</p>
        </div>
    </div>
</body>
</html>''')

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("".join(html_parts))
    logger.info(f"HTML report saved: {filepath}")
    return filepath
