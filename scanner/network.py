"""
Network Asset & Interface Scanner Module
Collects IP addresses (IPv4 & IPv6), MAC addresses, Default Gateway, DNS servers,
Network Interfaces (status, speed, MTU, traffic stats), and Active Sockets / Listening Ports.
"""

import os
import sys
import socket
import uuid
import urllib.request
import json
import subprocess
from typing import Dict, Any, List

try:
    import psutil
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False

from .logger import get_logger

logger = get_logger()

def _format_mac(mac_raw: int) -> str:
    """Formats 48-bit integer into standard colon-delimited MAC address."""
    hex_str = f"{mac_raw:012x}"
    return ":".join(hex_str[i:i+2] for i in range(0, 12, 2)).upper()

def get_primary_mac() -> str:
    """Retrieves primary host MAC address using standard library uuid.getnode()."""
    try:
        node = uuid.getnode()
        # Verify node is not randomly generated (multicast bit should not be set)
        if (node >> 40) & 1:
            logger.debug("uuid.getnode() returned a random multicast MAC")
        return _format_mac(node)
    except Exception as e:
        logger.warning(f"Error retrieving primary MAC address: {e}")
        return "00:00:00:00:00:00"

def get_public_ip(timeout: float = 2.0) -> str:
    """Attempts to fetch public IPv4 address from trusted public endpoints."""
    logger.debug("Querying public IP endpoint...")
    endpoints = [
        "https://api.ipify.org?format=json",
        "https://ifconfig.me/all.json",
        "https://icanhazip.com"
    ]
    for url in endpoints:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "NetAssetScanner/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as response:
                content = response.read().decode("utf-8").strip()
                if "{" in content:
                    data = json.loads(content)
                    return data.get("ip", data.get("ip_addr", content))
                return content
        except Exception:
            continue
    return "Offline / Isolated Lab (No Internet Access)"

def get_default_gateway_and_dns() -> Dict[str, Any]:
    """Detects default network gateway and DNS server addresses."""
    gateway = "N/A"
    dns_servers = []

    # Method 1: Linux / Unix /etc/resolv.conf
    if os.name != "nt" and os.path.exists("/etc/resolv.conf"):
        try:
            with open("/etc/resolv.conf", "r", encoding="utf-8") as f:
                for line in f:
                    if line.startswith("nameserver"):
                        parts = line.split()
                        if len(parts) > 1:
                            dns_servers.append(parts[1])
        except Exception as e:
            logger.debug(f"Error reading /etc/resolv.conf: {e}")

    # Method 2: Windows ipconfig / powershell fallback
    if os.name == "nt":
        try:
            output = subprocess.check_output("ipconfig", shell=True, text=True, stderr=subprocess.DEVNULL)
            for line in output.splitlines():
                if "Default Gateway" in line:
                    parts = line.split(":")
                    if len(parts) > 1 and parts[1].strip():
                        gateway = parts[1].strip()
                        break
        except Exception:
            pass

    if not dns_servers:
        # Fallback common DNS check
        dns_servers = ["127.0.0.53 (Systemd-resolved)" if os.path.exists("/run/systemd/resolve/resolv.conf") else "System Default"]

    return {
        "default_gateway": gateway,
        "dns_servers": dns_servers
    }

def get_network_interfaces() -> List[Dict[str, Any]]:
    """Collects all network interface adapters, IP bindings, MACs, and traffic counters."""
    logger.debug("Enumerating active network interfaces...")
    interfaces = []

    if HAS_PSUTIL:
        try:
            addrs = psutil.net_if_addrs()
            stats = psutil.net_if_stats()
            io_counters = psutil.net_io_counters(pernic=True)

            for iface_name, addr_list in addrs.items():
                iface_info = {
                    "interface_name": iface_name,
                    "is_up": False,
                    "speed_mbps": 0,
                    "mtu": 1500,
                    "mac_address": "N/A",
                    "ipv4_address": "N/A",
                    "netmask": "N/A",
                    "broadcast": "N/A",
                    "ipv6_addresses": [],
                    "bytes_sent": 0,
                    "bytes_recv": 0,
                    "packets_sent": 0,
                    "packets_recv": 0,
                    "errors_in": 0,
                    "errors_out": 0
                }

                # Link statistics
                if iface_name in stats:
                    st = stats[iface_name]
                    iface_info["is_up"] = st.isup
                    iface_info["speed_mbps"] = st.speed
                    iface_info["mtu"] = st.mtu

                # Traffic statistics
                if iface_name in io_counters:
                    io = io_counters[iface_name]
                    iface_info["bytes_sent"] = io.bytes_sent
                    iface_info["bytes_recv"] = io.bytes_recv
                    iface_info["packets_sent"] = io.packets_sent
                    iface_info["packets_recv"] = io.packets_recv
                    iface_info["errors_in"] = io.errin
                    iface_info["errors_out"] = io.errout

                # Addresses (IPv4, IPv6, MAC)
                for addr in addr_list:
                    # AF_INET = IPv4
                    if addr.family == socket.AF_INET:
                        iface_info["ipv4_address"] = addr.address
                        iface_info["netmask"] = addr.netmask or "N/A"
                        iface_info["broadcast"] = addr.broadcast or "N/A"
                    # AF_INET6 = IPv6
                    elif getattr(socket, "AF_INET6", None) and addr.family == socket.AF_INET6:
                        # strip scope id if present
                        ip6 = addr.address.split("%")[0]
                        iface_info["ipv6_addresses"].append(ip6)
                    # AF_LINK / MAC address (AF_LINK on BSD/macOS, AF_PACKET on Linux, -1 on Windows)
                    elif hasattr(psutil, "AF_LINK") and addr.family == psutil.AF_LINK:
                        if addr.address:
                            iface_info["mac_address"] = addr.address.upper()
                    elif addr.family == getattr(socket, "AF_PACKET", -1):
                        if addr.address:
                            iface_info["mac_address"] = addr.address.upper()

                interfaces.append(iface_info)
        except Exception as e:
            logger.warning(f"Error enumerating interfaces with psutil: {e}")
    else:
        # Standard library fallback
        hostname = socket.gethostname()
        try:
            local_ip = socket.gethostbyname(hostname)
        except Exception:
            local_ip = "127.0.0.1"

        interfaces.append({
            "interface_name": "Primary Adapter",
            "is_up": True,
            "speed_mbps": 1000,
            "mtu": 1500,
            "mac_address": get_primary_mac(),
            "ipv4_address": local_ip,
            "netmask": "255.255.255.0",
            "broadcast": "N/A",
            "ipv6_addresses": ["::1"],
            "bytes_sent": 0,
            "bytes_recv": 0,
            "packets_sent": 0,
            "packets_recv": 0,
            "errors_in": 0,
            "errors_out": 0
        })

    return interfaces

def get_active_connections_and_ports(limit: int = 25) -> List[Dict[str, Any]]:
    """Retrieves active network sockets and listening ports on the host."""
    logger.debug("Auditing active network connections and listening ports...")
    connections = []

    if HAS_PSUTIL:
        try:
            # Requires elevated privileges in some environments, handle gracefully
            net_conns = psutil.net_connections(kind="inet")
            for c in net_conns:
                laddr = f"{c.laddr.ip}:{c.laddr.port}" if c.laddr else "N/A"
                raddr = f"{c.raddr.ip}:{c.raddr.port}" if c.raddr else "None"
                
                proc_name = "N/A"
                if c.pid:
                    try:
                        proc = psutil.Process(c.pid)
                        proc_name = proc.name()
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        proc_name = "System/Protected"

                connections.append({
                    "family": "IPv4" if c.family == socket.AF_INET else "IPv6",
                    "type": "TCP" if c.type == socket.SOCK_STREAM else "UDP",
                    "local_address": laddr,
                    "remote_address": raddr,
                    "status": c.status or "LISTEN",
                    "pid": c.pid or "N/A",
                    "process_name": proc_name
                })
                if len(connections) >= limit:
                    break
        except (psutil.AccessDenied, PermissionError):
            logger.warning("Elevated privilege required to list all network sockets.")
            connections.append({
                "family": "IPv4",
                "type": "TCP",
                "local_address": "0.0.0.0:Protected",
                "remote_address": "None",
                "status": "REQUIRES_ELEVATION",
                "pid": "N/A",
                "process_name": "Run scanner with sudo/admin to view all sockets"
            })
        except Exception as e:
            logger.debug(f"Socket audit error: {e}")

    return connections

def collect_network_inventory() -> Dict[str, Any]:
    """Collects comprehensive network asset details."""
    hostname = socket.gethostname()
    try:
        fqdn = socket.getfqdn()
    except Exception:
        fqdn = hostname

    try:
        local_ip = socket.gethostbyname(hostname)
    except Exception:
        local_ip = "127.0.0.1"

    gw_dns = get_default_gateway_and_dns()
    interfaces = get_network_interfaces()
    primary_mac = get_primary_mac()

    # If any interface has a valid MAC and matches local IP, use that
    for iface in interfaces:
        if iface["ipv4_address"] == local_ip and iface["mac_address"] != "N/A":
            primary_mac = iface["mac_address"]
            break

    return {
        "hostname": hostname,
        "fqdn": fqdn,
        "local_ipv4": local_ip,
        "primary_mac": primary_mac,
        "public_ip": get_public_ip(),
        "default_gateway": gw_dns["default_gateway"],
        "dns_servers": gw_dns["dns_servers"],
        "interfaces": interfaces,
        "active_connections": get_active_connections_and_ports()
    }
