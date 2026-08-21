# 🎥 Video Demonstration Guide & Presentation Script
**Cyber Security & Ethical Hacking Internship — Task 1 Deliverable**  
**Target Duration:** 5 to 7 Minutes  
**Target Audience:** Technical Mentors & Assessment Evaluators  

---

## 1. Video Overview & Timecode Outline

| Segment | Duration | Focus Area | Visual on Screen |
| :---: | :---: | :--- | :--- |
| **00:00 - 00:45** | 45 sec | **Introduction & Objective** | Title Slide / Webcam / GitHub Repo |
| **00:45 - 02:00** | 75 sec | **Cybersecurity Lab Walkthrough** | Oracle VirtualBox & Kali Linux Desktop |
| **02:00 - 03:15** | 75 sec | **Linux Administration & Networking** | Kali Linux Terminal (Commands & Permissions) |
| **03:15 - 05:00** | 105 sec| **Python Asset Scanner Live Execution** | Interactive Menu & Report Generation |
| **05:00 - 05:45** | 45 sec | **Generated Reports Review** | Visual Studio Code / Browser (HTML Dashboard) |
| **05:45 - 06:15** | 30 sec | **Conclusion & Next Steps** | GitHub Commit History & Summary Slide |

---

## 2. Step-by-Step Presenter Script & Talking Points

### Segment 1: Introduction (00:00 - 00:45)
- **Talking Point:**  
  *"Hello everyone, my name is [Your Name], and this is my presentation for Task 1 of the Cyber Security and Ethical Hacking Internship. In this task, I have built a fully isolated cybersecurity lab environment, practiced core Linux system administration and networking concepts, and developed a complete Python-based Secure Network Asset Inventory and System Information Scanner."*
- **Action:** Show the project repository on GitHub and display the project `README.md`.

### Segment 2: VirtualBox & Lab Setup (00:45 - 02:00)
- **Talking Point:**  
  *"Let's examine the lab environment. I have configured Oracle VirtualBox with Kali Linux. Notice that the VM is configured with dual network adapters: Adapter 1 is set to NAT for safe package updates, while Adapter 2 is configured with Host-Only networking on subnet `192.168.56.0/24`. This guarantees that all penetration testing traffic remains completely contained within our private virtual lab."*
- **Action:** Open VirtualBox VM Settings -> Network Tab -> Demonstrate Adapter 1 (NAT) and Adapter 2 (Host-Only). Show the snapshot manager with baseline snapshots.

### Segment 3: Linux Administration & Networking (02:00 - 03:15)
- **Talking Point:**  
  *"Inside Kali Linux, let's look at key administration commands. We can inspect our network configuration with `ip a`, review open listening sockets with `ss -tuln`, and verify file permissions across the Linux Filesystem Hierarchy."*
- **Action:** Run `ip a`, `whoami`, `pwd`, and show permission details with `ls -la`.

### Segment 4: Python Asset Scanner Live Demonstration (03:15 - 05:00)
- **Talking Point:**  
  *"Now, let's run our custom Python security utility: the Secure Network Asset Inventory Scanner. I will launch it with `python main.py` to enter the interactive menu."*
- **Action:**
  1. Launch `python main.py`.
  2. Select Option `1`: View Host & Hardware Specs.
  3. Select Option `2`: View Network Asset Summary (Hostname, IP, MAC).
  4. Select Option `3`: View Active Network Interfaces.
  5. Select Option `5`: Execute Full Audit and export all reports.

### Segment 5: Generated Reports Review (05:00 - 05:45)
- **Talking Point:**  
  *"The scanner generates structured reports in five formats: Plaintext, JSON, CSV, Markdown, and a responsive HTML dashboard. Let's open the HTML dashboard report in the browser to view our executive summary, hardware gauges, and network interface metrics."*
- **Action:** Open `sample_reports/inventory_report.html` in the browser and scroll through the dark-mode dashboard.

### Segment 6: Conclusion (05:45 - 06:15)
- **Talking Point:**  
  *"In conclusion, this project establishes a rock-solid foundation in Linux, networking, and secure coding for ethical hacking. All code, reports, and documentation have been pushed to GitHub with clean commit history. Thank you!"*

---

## 3. Recording Recommendations & Quality Checklist
- **Screen Resolution:** 1920x1080 (1080p Full HD) at 60 FPS.
- **Audio:** Use a dedicated headset or USB microphone in a quiet room.
- **Terminal Font Size:** Increase terminal and VS Code font size (16pt+) for crisp video readability.
- **Software:** Use **OBS Studio** or **ShareX** for recording.
