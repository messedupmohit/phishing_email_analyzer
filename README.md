# Phishing Email Analyzer

## Overview

The Phishing Email Analyzer is a Python-based security tool designed to simulate **real-world SOC phishing email triage**. The tool analyses raw email files to identify phishing indicators by inspecting sender domains, embedded URLs, and correlating external threat intelligence. It produces an explainable risk verdict that mirrors how security analysts investigate suspicious emails under uncertainty.

This project is intended as a **portfolio-grade cybersecurity project**, demonstrating phishing detection techniques, threat intelligence usage, and analyst-style reasoning.

---

## Features

- **Email Parsing**: Parses raw `.eml` files to extract sender, subject, and email body.
- **URL Extraction & Refanging**: Identifies defanged URLs (`[.]`, `hxxp`, `hxxps`) and safely refangs them for analysis.
- **VirusTotal Reputation Check**: Checks extracted URLs against VirusTotal to identify known malicious or suspicious indicators.
- **WHOIS Domain Analysis**: Determines domain age to flag newly registered or suspicious domains.
- **Sender Domain Analysis**:

  - Detects brand impersonation
  - Identifies typosquatting (e.g. `m1crosoft`)
  - Flags domains using brand names with additional terms (e.g. `-support`, `-secure`)

- **Explainable Risk Assessment**: Produces a final verdict with clear reasons instead of assuming benign results when intelligence is missing.

---

## Requirements

- Python 3.x
- requests
- python-whois

---

## Installation

1. **Clone the repository**:

   ```bash
   git clone https://github.com/yourusername/phishing-email-analyzer.git
   cd phishing-email-analyzer
   ```

2. **Create and activate a virtual environment**:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Add your VirusTotal API key**:
   Open `vt_lookup.py` and add your API key:

   ```python
   API_KEY = "YOUR_VIRUSTOTAL_API_KEY"
   ```

---

## Usage

1. Place the email you want to analyse inside the `samples/` directory as a `.eml` file.

2. Run the analyzer:

   ```bash
   python main.py
   ```

3. The tool will output:

   - Extracted sender and subject
   - Sender domain analysis
   - Extracted URLs
   - Threat intelligence results
   - Final risk verdict with reasons

---

## Example Output

```text
--- EMAIL DETAILS ---
Sender: Microsoft Security <security-noreply@m1crosoft-support.com>
Subject: Unusual Sign-in Activity Detected

Sender Domain: m1crosoft-support.com

Extracted URLs:
- https://login-microsoft-secure.com/verify-session

Verdict: MEDIUM RISK – SUSPICIOUS

Reasons:
- No VirusTotal intelligence available
- Domain age could not be determined
- Possible typosquatting detected: 'm1crosoft' resembles 'microsoft'
- Sender domain contains brand name with additional terms
```

---

## Project Structure

```text
phishing-email-analyzer/
│
├── main.py
├── email_parser.py
├── url_extractor.py
├── vt_lookup.py
├── whois_check.py
├── sender_analysis.py
├── heuristics.py
├── requirements.txt
└── samples/
    └── sample_email.eml
```

---

## Future Improvements

- Command-line argument support (`--file email.eml`)
- Sender domain vs URL domain mismatch detection
- Social engineering / urgency keyword analysis
- Attachment hash analysis
- TXT / JSON report export
- MITRE ATT&CK mapping for phishing techniques

---
