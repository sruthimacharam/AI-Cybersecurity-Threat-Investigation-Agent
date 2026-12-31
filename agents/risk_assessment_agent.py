def assess_risk(email_findings, url_findings, ip_findings):

    risk_score = 0
    reasons = []

    # 1. Email indicators
    for finding in email_findings:

        if "Urgency indicator" in finding:
            risk_score += 2
            reasons.append(finding)

        elif "Sensitive information" in finding:
            risk_score += 3
            reasons.append(finding)

        elif "Generic greeting" in finding:
            risk_score += 1
            reasons.append(finding)

    # 2. URL indicators
    for item in url_findings:

        findings = item.get("findings", [])

        for finding in findings:

            if "HTTP instead of HTTPS" in finding:
                risk_score += 2
                reasons.append(finding)

            elif "suspicious keyword" in finding:
                risk_score += 2
                reasons.append(finding)

    # 3. IP indicators
    # Public IP alone does not increase risk.

    if risk_score >= 7:
        risk_level = "High"

    elif risk_score >= 3:
        risk_level = "Medium"

    else:
        risk_level = "Low"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "reasons": reasons
    }