def calculate_risk(vt_stats, domain_age):
    score = 0
    reasons = []

    # VirusTotal logic
    if vt_stats is None:
        score += 2
        reasons.append("No VirusTotal intelligence available")
    else:
        if vt_stats.get("malicious", 0) > 0:
            score += 5
            reasons.append("VirusTotal reports malicious detections")
        if vt_stats.get("suspicious", 0) > 0:
            score += 3
            reasons.append("VirusTotal reports suspicious detections")

    # WHOIS logic
    if domain_age is None:
        score += 2
        reasons.append("Domain age could not be determined")
    else:
        if domain_age < 30:
            score += 4
            reasons.append("Domain is newly registered (<30 days)")
        elif domain_age < 90:
            score += 2
            reasons.append("Domain is relatively new (<90 days)")

    # Final verdict
    if score >= 7:
        verdict = "HIGH RISK – LIKELY PHISHING"
    elif score >= 4:
        verdict = "MEDIUM RISK – SUSPICIOUS"
    else:
        verdict = "LOW RISK – LIKELY BENIGN"

    return verdict, reasons
