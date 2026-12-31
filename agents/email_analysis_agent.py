import re


def analyze_email(email_content):

    findings = []

    email_lower = email_content.lower()

    # Check urgency
    urgency_words = [
        "urgent", "immediately", "today",
        "account blocked", "suspended"
    ]

    for word in urgency_words:
        if word in email_lower:
            findings.append(f"Urgency indicator detected: {word}")

    # Check sensitive information requests
    sensitive_words = [
        "password", "bank details",
        "credit card", "otp", "verify your account"
    ]

    for word in sensitive_words:
        if word in email_lower:
            findings.append(f"Sensitive information indicator: {word}")

    # Check email personalization
    if "dear customer" in email_lower:
        findings.append("Generic greeting detected.")

    # Check suspicious links
    urls = re.findall(r'https?://\S+', email_content)

    if urls:
        findings.append(f"{len(urls)} URL(s) detected in email.")

    if not findings:
        findings.append("No obvious phishing indicators detected.")

    return findings