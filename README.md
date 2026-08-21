# 🛡️ Cybersecurity Foundations, Linux Administration & Secure Lab Environment
### **Cyber Security & Ethical Hacking Internship — Project Task 1**

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey.svg)](https://github.com)
[![Status](https://img.shields.io/badge/Status-Completed%20%26%20Verified-success.svg)](docs/lab_setup_report.md)
[![Security Level](https://img.shields.io/badge/Lab%20Isolation-Host--Only%20Segregated-critical.svg)](docs/lab_setup_report.md)

---

## 📌 Project Overview & Objective

In cybersecurity and ethical hacking, professionals cannot effectively defend enterprise infrastructure without first mastering **operating systems**, **networking protocols**, **virtualization**, and **defensive/offensive principles**. Furthermore, ethical security research requires building a **strictly isolated laboratory environment** where testing can be performed safely and legally.

This repository serves as the complete, production-ready submission for **Task 1** of the Cyber Security & Ethical Hacking Internship. It provides:
1. 🧪 **A Fully Configured Cybersecurity Lab:** Oracle VirtualBox with Kali Linux and isolated target VMs.
2. 💻 **Linux Administration & Networking Mastery:** 35+ commands, permission management, OSI/TCP-IP models, and subnetting.
3. 🛠️ **Secure Network Asset Inventory Application:** A modular, menu-driven Python 3 scanner that collects system hardware, active network adapters, MAC/IP mappings, open ports, and exports reports into TXT, JSON, CSV, Markdown, and interactive HTML formats.
4. 📚 **Comprehensive Technical Documentation:** In-depth lab setup reports, diagrams, interview Q&A study guide, and video presentation runbook.

---

## 🚀 Application Demo & Interactive CLI

```
================================================================================
   ____            _                 _   _      _   ____                                
  / ___|  ___  ___| |__   ___ _ __  | \ | | ___| |_/ ___|  ___ __ _ _ __  _ __   ___ _ __ 
  \___ \ / _ \/ __| '_ \ / _ \ '__| |  \| |/ _ \ __\___ \ / __/ _` | '_ \| '_ \ / _ \ '__|
   ___) |  __/ (__| | | |  __/ |    | |\  |  __/ |_ ___) | (_| (_| | | | | | | |  __/ |   
  |____/ \___|\___|_| |_|\___|_|    |_| \_|\___|\__|____/ \___\__,_|_| |_|_| |_|\___|_|   
                                                                                          
  >> SECURE NETWORK ASSET INVENTORY & SYSTEM INFORMATION SCANNER v1.0.0 <<
  >> Task 1: Cybersecurity Foundations, Linux Admin, Networking & Lab Setup <<
================================================================================

  SELECT AN AUDIT OPTION:
  ---------------------------------------------
  [1] View Host & System Hardware Information
  [2] View Network Summary (Hostname, IP, MAC, DNS)
  [3] View Detailed Network Interfaces Table
  [4] View Active Connections & Open Sockets
  [5] Run Full Audit & Export All Reports (TXT/JSON/CSV/MD/HTML)
  [6] Launch Automated Health & Baseline Check
  [0] Exit Application
  ---------------------------------------------
```

---

## 📂 Repository File Structure

```
cybersec-task1-lab-inventory/
├── README.md                          # Master project documentation & guide
├── requirements.txt                   # Optional dependencies (psutil, tabulate, colorama)
├── pyproject.toml                     # Modern Python build & packaging configuration
├── .gitignore                         # Git exclusion rules
├── LICENSE                            # MIT License
├── main.py                            # Application entry point (CLI & Menu)
├── scanner/
│   ├── __init__.py                    # Package metadata & ASCII banner
│   ├── core.py                        # System & hardware information collector
│   ├── network.py                     # Network adapters, IP/MAC, DNS, and socket scanner
│   ├── exporter.py                    # Multi-format report generator (TXT/JSON/CSV/MD/HTML)
│   ├── logger.py                      # Application event & rotating audit logger
│   └── cli.py                         # Interactive colored terminal UI & flag parser
├── tests/
│   ├── __init__.py
│   ├── test_core.py                   # System hardware metric tests
│   ├── test_network.py                # Network scanner & MAC validation tests
│   └── test_exporter.py               # Exporter codec validation tests
├── docs/
│   ├── lab_setup_report.md            # 3-5 Page comprehensive Lab Architecture Report
│   ├── linux_administration.md        # Linux FHS, 35+ commands, permissions, user management
│   ├── networking_fundamentals.md     # OSI 7-Layer, TCP/IP, Subnetting, Ports & Protocols
│   ├── cybersecurity_fundamentals.md  # CIA Triad, Threat-Vuln-Risk Matrix, Malware, AAA
│   ├── diagrams.md                    # Mermaid Architecture & Protocol Diagrams
│   ├── interview_preparation.md       # Technical Q&A for 16+ internship interview topics
│   └── video_demonstration_guide.md   # 5-7 Minute video presentation script & runbook
└── sample_reports/
    ├── sample_inventory.txt           # Structured plain-text inventory report
    ├── sample_inventory.json          # Structured JSON schema export
    ├── sample_inventory.csv           # Tabular CSV network interface report
    ├── sample_inventory.md            # GitHub-flavored markdown executive report
    └── sample_inventory.html          # Interactive dark-mode cybersecurity dashboard report
```

---

## ⚙️ Quickstart & Installation

### Prerequisites
- Python 3.8+ (Python 3.12+ recommended)
- Git

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/cybersec-task1-lab-inventory.git
cd cybersec-task1-lab-inventory
```

### 2. (Optional) Set Up Virtual Environment
```bash
# On Linux / macOS:
python3 -m venv venv
source venv/bin/activate

# On Windows (PowerShell):
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
> **Note:** The scanner is built with **zero hard dependencies**. If `psutil` or `colorama` are not installed, the tool gracefully falls back to Python's standard library (`socket`, `platform`, `uuid`, `subprocess`).

---

## 💻 Usage Instructions

### Interactive Menu Mode
Simply execute `main.py` without arguments to launch the colored terminal UI:
```bash
python main.py
```

### Automated Command-Line Flags
The scanner supports automated headless execution for CI/CD pipelines, security audits, and scheduled crons:

```bash
# Run full scan and display system + network summary:
python main.py --all

# Display system hardware and CPU/RAM/Disk metrics only:
python main.py --system

# Display network asset summary (Hostname, IPs, MAC, DNS):
python main.py --network

# Display active network interfaces in a formatted table:
python main.py --interfaces

# Display open listening network sockets and processes:
python main.py --ports

# Execute full audit and export reports in all 5 formats:
python main.py --all --export all --output ./sample_reports

# Export specific formats (JSON and HTML):
python main.py --export json,html --output ./sample_reports
```

---

## 🧪 Running Automated Unit Tests

A comprehensive test suite verifies core data collectors and multi-format exporters:
```bash
python -m unittest discover tests
```

---

## 📑 Deliverables & Technical References

| Deliverable | Description | Link |
| :--- | :--- | :--- |
| **Python Source Code** | Complete modular asset inventory scanner | [`scanner/`](scanner/) & [`main.py`](main.py) |
| **Lab Setup Report** | 3-5 page comprehensive lab architecture report | [lab_setup_report.md](docs/lab_setup_report.md) |
| **Linux Administration** | Linux FHS, 35+ terminal commands, permissions guide | [linux_administration.md](docs/linux_administration.md) |
| **Networking Fundamentals** | OSI 7-Layer, TCP/IP, Subnetting, Ports matrix | [networking_fundamentals.md](docs/networking_fundamentals.md) |
| **Cybersecurity Fundamentals** | CIA Triad, Threat modeling, Malware, IAM | [cybersecurity_fundamentals.md](docs/cybersecurity_fundamentals.md) |
| **Architecture Diagrams** | Lab topology, OSI stack, TCP/IP flow diagrams | [diagrams.md](docs/diagrams.md) |
| **Interview Preparation** | Answers to 16+ core internship interview questions | [interview_preparation.md](docs/interview_preparation.md) |
| **Video Demo Guide** | 5-7 minute demonstration video script & runbook | [video_demonstration_guide.md](docs/video_demonstration_guide.md) |
| **Sample Reports** | Pre-generated TXT, JSON, CSV, MD, and HTML reports | [`sample_reports/`](sample_reports/) |

---

## 🔒 Security & Ethical Guidelines
- All network scanning exercises must be performed **only** within authorized lab environments.
- Virtual machine network adapters for security testing are segregated on **Host-Only** subnets (`192.168.56.0/24`) to eliminate risk to production networks.

---

## 📄 License
This project is open-source and licensed under the [MIT License](LICENSE).
