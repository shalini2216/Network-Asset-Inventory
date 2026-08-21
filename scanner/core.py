"""
Core System Information & Hardware Metrics Collector
Retrieves operating system details, CPU statistics, memory usage, and disk partitions.
Gracefully handles environments where optional dependencies (psutil) may not be installed.
"""

import os
import sys
import time
import platform
import datetime
from typing import Dict, Any, List

try:
    import psutil
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False

from .logger import get_logger

logger = get_logger()

def _format_bytes(size_bytes: int) -> str:
    """Converts raw bytes to human-readable format (B, KB, MB, GB, TB)."""
    if size_bytes is None:
        return "N/A"
    power = 1024
    n = 0
    units = ["B", "KB", "MB", "GB", "TB", "PB"]
    size = float(size_bytes)
    while size >= power and n < len(units) - 1:
        size /= power
        n += 1
    return f"{size:.2f} {units[n]}"

def get_os_info() -> Dict[str, Any]:
    """Collects operating system and platform metadata."""
    logger.debug("Collecting Operating System metadata...")
    
    boot_time_ts = None
    uptime_str = "N/A"
    if HAS_PSUTIL:
        try:
            boot_time_ts = psutil.boot_time()
            uptime_seconds = time.time() - boot_time_ts
            uptime_str = str(datetime.timedelta(seconds=int(uptime_seconds)))
            boot_time_fmt = datetime.datetime.fromtimestamp(boot_time_ts).strftime("%Y-%m-%d %H:%M:%S")
        except Exception as e:
            logger.debug(f"Error calculating boot time: {e}")
            boot_time_fmt = "N/A"
    else:
        boot_time_fmt = "N/A (psutil required)"

    info = {
        "system": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "architecture": " ".join(platform.architecture()),
        "machine": platform.machine(),
        "processor": platform.processor() or "Unknown / N/A",
        "python_version": platform.python_version(),
        "python_executable": sys.executable,
        "boot_time": boot_time_fmt,
        "uptime": uptime_str,
        "node": platform.node(),
    }
    
    # Check for Linux distribution details if on Linux
    if platform.system() == "Linux":
        try:
            if hasattr(platform, "freedesktop_os_release"):
                os_rel = platform.freedesktop_os_release()
                info["distribution"] = os_rel.get("PRETTY_NAME", os_rel.get("NAME", "Linux"))
            elif os.path.exists("/etc/os-release"):
                with open("/etc/os-release", "r", encoding="utf-8") as f:
                    for line in f:
                        if line.startswith("PRETTY_NAME="):
                            info["distribution"] = line.split("=", 1)[1].strip('\"\n')
                            break
        except Exception as e:
            logger.debug(f"Linux distro detection error: {e}")
            info["distribution"] = "Linux Generic"
    else:
        info["distribution"] = f"{platform.system()} {platform.release()}"

    return info

def get_cpu_info() -> Dict[str, Any]:
    """Collects CPU hardware specs and real-time utilization."""
    logger.debug("Collecting CPU metrics...")
    cpu_data = {
        "physical_cores": os.cpu_count() or 1,
        "logical_cores": os.cpu_count() or 1,
        "current_frequency_mhz": "N/A",
        "min_frequency_mhz": "N/A",
        "max_frequency_mhz": "N/A",
        "total_utilization_percent": 0.0,
        "per_cpu_percent": []
    }

    if HAS_PSUTIL:
        try:
            cpu_data["physical_cores"] = psutil.cpu_count(logical=False) or os.cpu_count()
            cpu_data["logical_cores"] = psutil.cpu_count(logical=True) or os.cpu_count()
            
            freq = psutil.cpu_freq()
            if freq:
                cpu_data["current_frequency_mhz"] = round(freq.current, 2)
                cpu_data["min_frequency_mhz"] = round(freq.min, 2) if freq.min else "N/A"
                cpu_data["max_frequency_mhz"] = round(freq.max, 2) if freq.max else "N/A"

            cpu_data["total_utilization_percent"] = psutil.cpu_percent(interval=0.2)
            cpu_data["per_cpu_percent"] = psutil.cpu_percent(interval=0.2, percpu=True)
        except Exception as e:
            logger.warning(f"Error gathering detailed CPU info with psutil: {e}")

    return cpu_data

def get_memory_info() -> Dict[str, Any]:
    """Collects virtual memory (RAM) and swap space usage."""
    logger.debug("Collecting Memory metrics...")
    mem_data = {
        "ram_total": "N/A",
        "ram_total_raw": 0,
        "ram_available": "N/A",
        "ram_used": "N/A",
        "ram_free": "N/A",
        "ram_percent": 0.0,
        "swap_total": "N/A",
        "swap_used": "N/A",
        "swap_free": "N/A",
        "swap_percent": 0.0
    }

    if HAS_PSUTIL:
        try:
            vmem = psutil.virtual_memory()
            mem_data["ram_total"] = _format_bytes(vmem.total)
            mem_data["ram_total_raw"] = vmem.total
            mem_data["ram_available"] = _format_bytes(vmem.available)
            mem_data["ram_used"] = _format_bytes(vmem.used)
            mem_data["ram_free"] = _format_bytes(vmem.free)
            mem_data["ram_percent"] = vmem.percent

            swap = psutil.swap_memory()
            mem_data["swap_total"] = _format_bytes(swap.total)
            mem_data["swap_used"] = _format_bytes(swap.used)
            mem_data["swap_free"] = _format_bytes(swap.free)
            mem_data["swap_percent"] = swap.percent
        except Exception as e:
            logger.warning(f"Error gathering memory statistics: {e}")

    return mem_data

def get_disk_info() -> List[Dict[str, Any]]:
    """Collects disk partitions, filesystem types, and storage usage statistics."""
    logger.debug("Collecting Disk Storage partitions...")
    partitions_list = []

    if HAS_PSUTIL:
        try:
            partitions = psutil.disk_partitions(all=False)
            for part in partitions:
                try:
                    usage = psutil.disk_usage(part.mountpoint)
                    partitions_list.append({
                        "device": part.device,
                        "mountpoint": part.mountpoint,
                        "fstype": part.fstype,
                        "opts": part.opts,
                        "total": _format_bytes(usage.total),
                        "used": _format_bytes(usage.used),
                        "free": _format_bytes(usage.free),
                        "percent": usage.percent
                    })
                except (PermissionError, OSError):
                    # Inaccessible or unmounted optical drives / removable media
                    continue
        except Exception as e:
            logger.warning(f"Error gathering disk partitions: {e}")
    else:
        # Fallback to standard library os.statvfs or basic root disk check
        try:
            root_path = "C:\\" if os.name == "nt" else "/"
            total, used, free = 0, 0, 0
            if hasattr(os, "statvfs"):
                st = os.statvfs(root_path)
                free = st.f_bavail * st.f_frsize
                total = st.f_blocks * st.f_frsize
                used = (st.f_blocks - st.f_bfree) * st.f_frsize
            partitions_list.append({
                "device": "Root / System Drive",
                "mountpoint": root_path,
                "fstype": "Native",
                "opts": "rw",
                "total": _format_bytes(total) if total else "N/A",
                "used": _format_bytes(used) if used else "N/A",
                "free": _format_bytes(free) if free else "N/A",
                "percent": round((used / total * 100), 1) if total else 0.0
            })
        except Exception as e:
            logger.debug(f"Disk fallback error: {e}")

    return partitions_list

def collect_system_summary() -> Dict[str, Any]:
    """Collects complete system hardware and OS audit data."""
    return {
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "os_info": get_os_info(),
        "cpu_info": get_cpu_info(),
        "memory_info": get_memory_info(),
        "disk_info": get_disk_info()
    }
