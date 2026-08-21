# 🐧 Linux Administration & Command-Line Reference Guide
**Cyber Security & Ethical Hacking Internship — Task 1 Reference**  
**Operating System Focus:** Kali Linux / Debian / Ubuntu  
**Author:** Cyber Security Intern  

---

## 1. The Linux Filesystem Hierarchy Standard (FHS)

Unlike Windows (which uses drive letters such as `C:\` and `D:\`), Linux organizes all files and directories hierarchically under a single root directory denoted by a forward slash (`/`).

```
/ (Root Directory)
├── bin      -> Essential user command binaries (ls, cp, rm, ping)
├── sbin     -> System administration binaries for root (fdisk, ifconfig, iptables)
├── etc      -> System-wide configuration files (passwd, shadow, hosts, resolv.conf)
├── home     -> User personal directories (/home/kali, /home/alice)
├── root     -> Home directory for the root superuser
├── var      -> Variable data files (logs in /var/log, mail, web server roots in /var/www)
├── usr      -> User binaries, libraries, and documentation (/usr/bin, /usr/share/wordlists)
├── tmp      -> Temporary storage space (world-writable, cleared on reboot)
├── dev      -> Device special files representing hardware (/dev/sda, /dev/urandom)
├── proc     -> Virtual pseudo-filesystem exposing running kernel and process metrics
├── sys      -> Virtual pseudo-filesystem exposing hardware and kernel driver parameters
├── opt      -> Optional third-party software add-on packages
├── mnt      -> Temporary mount point for filesystems mounted by administrators
└── media    -> Auto-mount points for removable media (USB drives, CD-ROMs)
```

### Critical Directories for Cybersecurity Professionals:
- `/etc/passwd`: Stores user account records (readable by all users).
- `/etc/shadow`: Stores salted cryptographic password hashes (readable **only** by root).
- `/etc/sudoers`: Defines administrative privilege escalation rules.
- `/var/log/auth.log` (Debian/Kali) or `/var/log/secure` (RHEL/CentOS): Records all login attempts, SSH sessions, and `sudo` privilege usage — prime location for forensic investigation.
- `/usr/share/wordlists/`: Default repository for ethical hacking dictionaries (e.g., `rockyou.txt`).

---

## 2. Comprehensive 35+ Essential Linux Terminal Commands

### 2.1 Navigation & File Management
| Command | Syntax / Example | Description |
| :--- | :--- | :--- |
| `pwd` | `pwd` | Print Working Directory — displays absolute path of current folder. |
| `ls` | `ls -la` | List all directory contents including hidden files (`.`), file permissions, and sizes. |
| `cd` | `cd /var/log` | Change directory to `/var/log`; `cd ..` moves up one level; `cd ~` returns home. |
| `mkdir` | `mkdir -p ~/lab/scans` | Make directory; `-p` flag creates nested parent directories recursively. |
| `touch` | `touch target_hosts.txt` | Creates an empty file or updates the access/modification timestamp of an existing file. |
| `cp` | `cp -r /etc/hosts ~/backup/` | Copy files or directories; `-r` copies subdirectories recursively. |
| `mv` | `mv old_scan.txt new_scan.txt` | Move or rename files and directories. |
| `rm` | `rm -rf /tmp/scratch_dir` | Remove files; `-r` enables recursive deletion; `-f` forces without prompt. |
| `cat` | `cat /etc/os-release` | Concatenates and displays entire file contents to standard output. |
| `less` | `less /var/log/syslog` | Interactive pager allowing forward/backward scrolling through large files. |
| `head` | `head -n 20 /etc/passwd` | Displays the first `n` lines of a file (default: 10 lines). |
| `tail` | `tail -f /var/log/auth.log` | Displays the last `n` lines; `-f` flag monitors file additions in real time. |
| `grep` | `grep -rnw "root" /etc/` | Searches files for matching text patterns using regular expressions. |
| `find` | `find / -type f -perm -4000 2>/dev/null` | Searches filesystem for files matching criteria (e.g., finding SUID binaries). |
| `diff` | `diff before_scan.txt after_scan.txt` | Compares two files line by line and highlights discrepancies. |

### 2.2 User & Group Administration
| Command | Syntax / Example | Description |
| :--- | :--- | :--- |
| `useradd` | `sudo useradd -m -s /bin/bash analyst` | Creates a new user with home directory (`-m`) and bash shell (`-s`). |
| `passwd` | `sudo passwd analyst` | Sets or changes the password for a user account. |
| `usermod` | `sudo usermod -aG sudo analyst` | Appends (`-a`) the user to a secondary group (`-G`), such as `sudo`. |
| `userdel` | `sudo userdel -r analyst` | Deletes a user account and purges their home directory (`-r`). |
| `groupadd`| `sudo groupadd security_ops` | Creates a new user group for role-based file access management. |
| `id` | `id kali` | Prints real/effective user ID (UID), primary group ID (GID), and group memberships. |
| `whoami` | `whoami` | Displays the username of the active shell session. |
| `w` / `who` | `w` | Displays currently logged-in users, system load averages, and active processes. |
| `su` | `su - analyst` | Switch user session; the hyphen `-` simulates a complete login shell with user env. |
| `sudo` | `sudo python3 main.py` | Executes a command with elevated superuser (root) privileges. |

### 2.3 File Permissions & Ownership
In Linux, every file and directory has permissions split across three entities: **User/Owner (`u`)**, **Group (`g`)**, and **Others (`o`)**.

```
- r w x  r - x  r - -    1  kali  kali  4096  Aug 20 21:00  scanner.py
  |---|  |---|  |---|
  Owner  Group  Others
 (Read/ (Read/  (Read
  Write/ Exec)   Only)
  Exec)
```

| Permission Type | Character Flag | Numeric (Octal) Value | Meaning on Files | Meaning on Directories |
| :--- | :---: | :---: | :--- | :--- |
| **Read** | `r` | `4` | View file content | List folder contents (`ls`) |
| **Write** | `w` | `2` | Modify file content | Create / delete files in folder |
| **Execute** | `x` | `1` | Run as executable script/binary | Enter / traverse folder (`cd`) |
| **No Access** | `-` | `0` | No access granted | No access granted |

#### Octal Permission Calculation:
- `rwx` = $4 + 2 + 1 = 7$ (Full read, write, execute)
- `rw-` = $4 + 2 + 0 = 6$ (Read and write)
- `r-x` = $4 + 0 + 1 = 5$ (Read and execute)
- `r--` = $4 + 0 + 0 = 4$ (Read only)
- `---` = $0 + 0 + 0 = 0$ (No access)

#### Permission & Ownership Commands:
| Command | Syntax / Example | Description |
| :--- | :--- | :--- |
| `chmod` | `chmod 755 main.py` | Sets permissions: Owner=7 (`rwx`), Group=5 (`r-x`), Others=5 (`r-x`). |
| `chmod (sym)` | `chmod u+x,go-w script.sh` | Grants owner execute (`u+x`) and strips group/others write access (`go-w`). |
| `chown` | `sudo chown analyst:security_ops file.txt` | Modifies file owner (`analyst`) and group (`security_ops`). |
| `chgrp` | `sudo chgrp security_ops scan_report.json` | Changes group ownership of a file or directory. |
| `umask` | `umask 027` | Sets default permission mask applied to newly created files and directories. |

### 2.4 Package Management & System Operations
| Command | Syntax / Example | Description |
| :--- | :--- | :--- |
| `apt update` | `sudo apt update` | Synchronizes local package indexes with upstream repositories. |
| `apt upgrade`| `sudo apt upgrade -y` | Upgrades installed packages to their newest available versions. |
| `apt install`| `sudo apt install -y wireshark` | Downloads and installs a specified package and dependencies. |
| `dpkg` | `sudo dpkg -i package.deb` | Directly installs a local Debian `.deb` package file. |
| `systemctl` | `sudo systemctl status ssh` | Checks status, starts (`start`), stops (`stop`), or enables (`enable`) services. |
| `ps` | `ps aux` | Lists all active processes across all users with CPU/memory metrics and PID. |
| `kill` | `kill -9 1234` | Sends `SIGKILL` (signal 9) to terminate process ID `1234` immediately. |
| `ip` | `ip a` / `ip r` | Displays IP addresses, interfaces, and the kernel routing table. |
| `ss` | `ss -tulpn` | Socket Statistics — lists open listening TCP/UDP ports with associated PIDs. |

---

## 3. Practical Linux Administration Lab Exercises

### Exercise 1: User & Permission Isolation
```bash
# 1. Create a security analyst group
sudo groupadd secops

# 2. Create analyst user and assign to group
sudo useradd -m -s /bin/bash analyst1
sudo usermod -aG secops analyst1

# 3. Create a restricted audit directory
sudo mkdir -p /opt/audit_reports
sudo chown root:secops /opt/audit_reports
sudo chmod 770 /opt/audit_reports

# 4. Verify permissions
ls -ld /opt/audit_reports
# Output: drwxrwx--- 2 root secops 4096 Aug 20 21:00 /opt/audit_reports
```

### Exercise 2: Auditing SUID Binaries (Privilege Escalation Vector)
```bash
# Find all binaries with SUID permission bit set
find / -perm -u=s -type f 2>/dev/null
```
> **Security Insight:** SUID (Set User ID) allows a binary to execute with the privileges of the file owner (often root) regardless of who launches it. Auditing SUID files is an essential step in system hardening and penetration testing.
