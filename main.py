from email_parser import parse_email
from url_extractor import extract_urls
from vt_lookup import check_url_vt
from whois_check import extract_domain, get_domain_age
from heuristics import calculate_risk
from sender_analysis import extract_sender_domain, analyze_sender_domain

EMAIL_FILE = "samples/sample_email.eml"

def main():
    # 1. Parse email FIRST
    email_data = parse_email(EMAIL_FILE)

    print("\n--- EMAIL DETAILS ---")
    print("Sender:", email_data["sender"])
    print("Subject:", email_data["subject"])

    # 2. Sender domain analysis
    sender_domain = extract_sender_domain(email_data["sender"])
    print("\nSender Domain:", sender_domain)

    sender_score, sender_findings = analyze_sender_domain(sender_domain)

    # 3. URL extraction
    urls = extract_urls(email_data["body"])
    print("\nExtracted URLs:", urls)

    reasons = []

    # 4. Analyze URLs
    for url in urls:
        print(f"\nAnalyzing URL: {url}")

        vt_stats = check_url_vt(url)
        domain = extract_domain(url)
        domain_age = get_domain_age(domain)

        print("VirusTotal:", vt_stats)
        print("Domain Age (days):", domain_age)

        verdict, analysis_reasons = calculate_risk(vt_stats, domain_age)
        reasons.extend(analysis_reasons)

    # 5. Add sender findings
    reasons.extend(sender_findings)

    # 6. Final output
    print("\nVerdict:", verdict)
    print("\nReasons:")
    for r in reasons:
        print("-", r)

if __name__ == "__main__":
    main()
