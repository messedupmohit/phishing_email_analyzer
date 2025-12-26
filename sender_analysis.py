import re
from difflib import SequenceMatcher

KNOWN_BRANDS = [
    "microsoft",
    "google",
    "paypal",
    "apple",
    "amazon",
    "meta",
    "facebook",
    "netflix"
]

def extract_sender_domain(sender):
    match = re.search(r'@([\w\.-]+)', sender)
    return match.group(1).lower() if match else None

def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

def analyze_sender_domain(sender_domain):
    findings = []
    score = 0

    if not sender_domain:
        findings.append("Unable to extract sender domain")
        score += 2
        return score, findings

    base_domain = sender_domain.split(".")[0]

    # 🔹 Split on hyphens to analyze tokens
    tokens = base_domain.split("-")

    for token in tokens:
        for brand in KNOWN_BRANDS:
            sim = similarity(token, brand)

            # Typosquatting (m1crosoft vs microsoft)
            if 0.75 < sim < 0.98:
                findings.append(
                    f"Possible typosquatting detected: '{token}' resembles '{brand}'"
                )
                score += 4

            # Brand name with extra terms
            if brand in base_domain and base_domain != brand:
                findings.append(
                    f"Sender domain contains brand name with additional terms: '{base_domain}'"
                )
                score += 3

    return score, findings
