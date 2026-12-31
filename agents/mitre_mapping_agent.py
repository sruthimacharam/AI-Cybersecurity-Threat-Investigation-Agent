
def map_mitre_techniques(email_findings, url_findings):

    techniques = []

    phishing_indicators = [
        "Urgency indicator",
        "Sensitive information",
        "Generic greeting"
    ]

    detected_phishing = any(
        any(indicator in finding for indicator in phishing_indicators)
        for finding in email_findings
    )

    if detected_phishing:
        techniques.append({
            "technique_id": "T1566",
            "technique_name": "Phishing",
            "tactic": "Initial Access",
            "evidence": "Phishing-related email indicators detected.",
            "confidence": "Potential"
        })

    if url_findings:
        techniques.append({
            "technique_id": "T1566.002",
            "technique_name": "Spearphishing Link",
            "tactic": "Initial Access",
            "evidence": "Email contains a URL.",
            "confidence": "Potential"
        })

    if not techniques:
        techniques.append({
            "technique_id": "None",
            "technique_name": "No potential technique identified",
            "tactic": "Unknown",
            "evidence": "Insufficient indicators.",
            "confidence": "Not assessed"
        })

    return techniques
