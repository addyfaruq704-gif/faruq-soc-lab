# FARUQ SOC LAB - Built on Android Termux

**Faruq Addy | Kapsabet, Kenya | Aspiring SOC Analyst**
Built entirely on a phone. No Kali. No laptop. Just Termux + Python.

## What I Built
A full SOC Lab on Android that detects, blocks, and reports real attacks in a controlled lab environment.

## What I Did

### 1. SOC Detection & Blocking
- Monitored `auth.log` for brute-force attacks
- Detected brute-force from IP `45.155.204.10`
- Blocked the attacker IP
- Wrote incident report to `reports/incident_001.txt`

### 2. Network Sniffing Lab
- Built Python sniffer on port 8000
- Captured credentials over plain HTTP in lab
- Learned why HTTPS matters

### 3. Phishing Lab
- Built local Instagram clone on port 8081 (lab only)
- Captured credentials via trust / social engineering
- Documented how to detect phishing

### 4. Password Cracking Lab
- Created MD5 hash in lab
- Cracked weak password in 7 tries with wordlist
- Strong password was NOT cracked - proves password strength works

### 5. XSS Lab
- Built vulnerable web app on localhost
- Injected script successfully
- Fixed it with sanitization + CSP

## Repo Structure
faruq-soc-lab/
├── attacker/ - Simulated attacker scripts (lab only)
├── victim/ - Simulated victim app (lab only)
├── soc/ - Detection scripts
├── reports/ - Incident reports
└── README.md

## Skills Proven
Python | Linux / Termux | HTTP | Web Security | SOC Triage | Incident Reporting | Social Engineering Defense

## Next Goal
TryHackMe | LetsDefend SOC | Bug Bounty | Junior SOC Analyst Role

## Disclaimer
All labs were done on my own device, localhost only, with authorization. No real systems were attacked.

---
Connect: github.com/addyf704-gif
