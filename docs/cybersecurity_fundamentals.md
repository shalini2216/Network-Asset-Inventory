# 🛡️ Cybersecurity Fundamentals & Security Engineering
**Cyber Security & Ethical Hacking Internship — Task 1 Reference**  
**Author:** Cyber Security Intern  

---

## 1. The CIA Triad

The **CIA Triad** (Confidentiality, Integrity, Availability) represents the foundational model guiding all information security policies, architectural controls, and risk management assessments.

```
                       +----------------------+
                       |   CONFIDENTIALITY    |
                       | (Encryption, IAM)    |
                       +----------------------+
                              /        \
                             /          \
                            /   SECURITY \
                           /     BALANCE  \
                          /                \
          +--------------------+      +--------------------+
          |     INTEGRITY      |======|    AVAILABILITY    |
          | (Hashing, Auditing)|      | (Redundancy, DDoS) |
          +--------------------+      +--------------------+
```

### 1.1 Confidentiality
- **Definition:** Ensures that sensitive data, systems, and assets are accessible **only** to authorized entities (users, processes, or devices).
- **Core Controls:** AES-256 encryption at rest, TLS 1.3 encryption in transit, Role-Based Access Control (RBAC), Least Privilege policies, data masking.
- **Example Breach:** Exposure of database credentials or exfiltration of proprietary patient records.

### 1.2 Integrity
- **Definition:** Assures that data and system states are accurate, trustworthy, and protected from unauthorized modification, tampering, or deletion.
- **Core Controls:** Cryptographic hash functions (SHA-256), Digital Signatures, File Integrity Monitoring (FIM), database ACID constraints, version control.
- **Example Breach:** An attacker intercepting an unencrypted software update and injecting a malicious backdoor (e.g., Supply Chain attack).

### 1.3 Availability
- **Definition:** Guarantees that authorized users have uninterrupted, timely, and reliable access to systems, data, and critical business services.
- **Core Controls:** Redundant hardware (RAID, dual power), Multi-Region High Availability (HA), Load Balancers, DDoS Mitigation (Cloudflare, AWS Shield), Disaster Recovery backups.
- **Example Breach:** A Distributed Denial of Service (DDoS) attack saturating web servers, causing an outage for legitimate banking customers.

---

## 2. Threat, Vulnerability, and Risk Modeling

In cybersecurity engineering, risk is quantified through a mathematical relationship between threats, vulnerabilities, and asset value:

$$\text{Risk} = \text{Threat} \times \text{Vulnerability} \times \text{Asset Value} - \text{Security Controls}$$

### Key Term Definitions:
1. **Asset:** Anything of value to an organization (data, infrastructure, credentials, reputation).
2. **Vulnerability:** A weakness, flaw, or misconfiguration in software, hardware, or operational procedures (e.g., unpatched SMB port, buffer overflow, default password).
3. **Threat:** Any natural or human event with the potential to exploit a vulnerability and cause harm (e.g., ransomware group, malicious insider, earthquake).
4. **Threat Actor:** The individual or entity executing the threat (e.g., Nation-State APT, Script Kiddie, Hacktivist, Cybercriminal).
5. **Exploit:** Code or a technique utilized to take advantage of a specific vulnerability.

### 2.1 The Risk Heatmap Matrix
Organizations categorize risks to prioritize remediation efforts:

| Likelihood / Impact | Low Impact | Medium Impact | High Impact | Critical Impact |
| :--- | :---: | :---: | :---: | :---: |
| **Almost Certain** | Medium | High | **CRITICAL** | **CRITICAL** |
| **Likely** | Low | Medium | High | **CRITICAL** |
| **Possible** | Low | Medium | High | High |
| **Unlikely** | Low | Low | Medium | Medium |

### 2.2 Risk Treatment Options:
- **Mitigation (Reduction):** Implementing controls (e.g., applying security patches, deploying firewalls).
- **Transfer (Sharing):** Purchasing cyber insurance or outsourcing server management to a certified cloud provider.
- **Acceptance:** Acknowledging the risk when remediation costs exceed potential asset loss.
- **Avoidance:** Discontinuing the risky activity altogether (e.g., decommissioning an obsolete legacy server).

---

## 3. Malware Taxonomy

Malware (Malicious Software) is software designed with the explicit intent to damage, disrupt, or gain unauthorized access to computer systems.

```
Malware Categories
├── Viruses         -> Requires a host file and user execution to replicate and spread.
├── Worms           -> Standalone malware that self-replicates across networks automatically.
├── Trojans         -> Disguised as legitimate software to deceive users into installing it.
├── Ransomware      -> Encrypts victim files and demands payment for the decryption key.
├── Spyware         -> Secretly monitors user activity, keystrokes, and sensitive credentials.
├── Rootkits        -> Operates at kernel level to conceal malware presence from antivirus.
├── Botnets         -> Network of compromised zombie machines controlled by a C2 server.
└── Keyloggers      -> Captures physical or virtual keyboard strokes to harvest credentials.
```

---

## 4. Social Engineering Techniques

Human psychological vulnerabilities are frequently exploited to bypass technical perimeter firewalls:

1. **Phishing:** Broad, mass-email campaigns impersonating trusted entities (banks, Microsoft, Google) with malicious links or attachments.
2. **Spear Phishing:** Highly tailored phishing attacks targeted at specific individuals or departments using reconnaissance data.
3. **Whaling:** Spear phishing directed exclusively at executive leadership (CEOs, CFOs, CTOs).
4. **Vishing (Voice Phishing):** Phone calls using caller ID spoofing and social pressure to elicit passwords or 2FA codes.
5. **Pretexting:** Fabricating a detailed false scenario (e.g., pretending to be internal IT support) to manipulate victims into revealing confidential information.
6. **Baiting:** Leaving malware-infected physical media (e.g., branded USB sticks) in public spaces to entice users into plugging them in.
7. **Tailgating / Piggybacking:** Physically following an authorized employee through a secure security door or turnstile without badging in.

---

## 5. Identity & Access Management (IAM) & The AAA Framework

### 5.1 Authentication Factors
Authentication verifies **identity** ("Who are you?"). Multi-Factor Authentication (MFA) requires two or more distinct categories:
- **Something You Know:** Password, PIN, security question.
- **Something You Have:** Hardware token (YubiKey), smartphone authenticator app (TOTP), SMS OTP.
- **Something You Are (Biometrics):** Fingerprint, facial recognition, iris scan, voiceprint.

### 5.2 The AAA Framework
1. **Authentication:** Verification of claimed identity.
2. **Authorization:** Granting specific permissions and access rights (What are you allowed to do?).
3. **Accounting (Auditing):** Logging and tracking user activities (What did you do, and when did you do it?).

---

## 6. Ethical Hacking vs. Malicious Hacking

| Dimension | Ethical Hacker (White Hat) | Malicious Hacker (Black Hat) |
| :--- | :--- | :--- |
| **Authorization** | Explicit written legal permission (Rules of Engagement). | Unauthorized; violates computer crime laws. |
| **Intent** | Strengthen security posture and identify weaknesses. | Personal gain, extortion, disruption, espionage. |
| **Disclosure** | Responsible, confidential vulnerability reporting to owner. | Exploitation, data selling on darknet, public leaking. |
| **Scope** | Strict adherence to predefined target IP and time boundaries. | No boundaries; exploits any reachable system. |

### The 5 Phases of Ethical Hacking:
```
1. Reconnaissance  -> Passive and active intelligence gathering on target.
2. Scanning        -> Port scanning, vulnerability scanning, service enumeration.
3. Gaining Access  -> Exploiting discovered vulnerabilities to establish foothold.
4. Maintaining     -> Establishing persistence, privilege escalation, pivoting.
5. Analysis/Report -> Documenting findings, risk scores, and remediation guidance.
```
