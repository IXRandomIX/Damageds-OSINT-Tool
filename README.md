# Damaged's OSINT Tool
# Kali Linux Advanced OSINT Tool

A comprehensive Open Source Intelligence (OSINT) toolkit designed for penetration testers and investigators. This tool aggregates data from social media platforms, breach databases, and phone directories to build a full profile of a target.

## Features
- **Social Media Lookup**: Search by username across Facebook, Snapchat, TikTok, and Discord.
- **Phone Number Intelligence**: Reverse lookup phone numbers to find names, addresses, and carrier details.
- **Breach Aggregation**: Search multiple breach databases to find associated emails, passwords, and IPs.
- **Password & Email Analysis**: Verify if an email or password has been exposed in known breaches.
- **Comprehensive Reporting**: Outputs detailed JSON reports including street addresses, full names, and IP history.

## Requirements
- Python 3.9+
- Kali Linux (recommended)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/IXRandomIX/Damageds-OSINT-Tool
   cd Damageds-OSINT-Tool

2. Install dependencies:
   ```bash
   pip install -r requirements.txt

3. Usage
Basic Run
    ```bash
    python3 osint_tool.py

Interactive Mode
The tool will prompt you for:

Target Username (for Social Media)
Target Phone Number (for Phone Lookup)
Target Email (for Breach & Password check)
Target Password (to check against breach database)
Output
Results are saved in output_report.json and displayed in the terminal.

Configuration
Edit config.json to add your own API keys (e.g., for Truecaller or HaveIBeenPwned).

Author
Created for OSINT enthusiasts on Kali Linux.

---

### 2. requirements.txt

```text
requests>=2.31.0
jsonschema>=4.19.0
colorama>=0.4.6
