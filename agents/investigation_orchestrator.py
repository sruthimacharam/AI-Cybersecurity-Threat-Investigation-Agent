
import re

from agents.email_analysis_agent import analyze_email
from agents.threat_intelligence_agent import analyze_threat_intelligence
from agents.risk_assessment_agent import assess_risk
from agents.mitre_mapping_agent import map_mitre_techniques

from tools.url_analysis import analyze_url
from tools.ip_analysis import analyze_ip


def run_investigation(email_content):

    # 1. Email Analysis Agent
    email_findings = analyze_email(email_content)

    # 2. URL Analysis Agent
    urls = re.findall(r'https?://\S+', email_content)
    urls = [url.rstrip(".,);]") for url in urls]

    url_findings = []

    for url in urls:
        url_findings.append({
            "url": url,
            "findings": analyze_url(url)
        })

    # 3. IP Analysis Agent
    ips = re.findall(
        r'\b(?:\d{1,3}\.){3}\d{1,3}\b',
        email_content
    )

    ip_findings = []

    for ip in ips:
        ip_findings.append({
            "ip": ip,
            "findings": analyze_ip(ip)
        })

    # 4. Threat Intelligence Analysis
    indicators = urls + ips

    threat_intelligence_findings = (
        analyze_threat_intelligence(indicators)
    )

    # 5. Risk Assessment
    risk_result = assess_risk(
        email_findings,
        url_findings,
        ip_findings
    )

    # 6. MITRE ATT&CK Mapping
    mitre_findings = map_mitre_techniques(
        email_findings,
        url_findings
    )

    # 7. Collect all investigation results
    investigation_results = {
        "email_findings": email_findings,
        "url_findings": url_findings,
        "ip_findings": ip_findings,
        "threat_intelligence": threat_intelligence_findings,
        "risk_assessment": risk_result,
        "mitre_attack": mitre_findings
    }

    return investigation_results
