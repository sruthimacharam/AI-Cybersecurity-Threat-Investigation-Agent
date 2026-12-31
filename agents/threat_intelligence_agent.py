import ipaddress
from urllib.parse import urlparse


def analyze_threat_intelligence(indicators):

    findings = []

    for indicator in indicators:

        indicator = indicator.strip()

        # Check whether indicator is an IP
        try:
            ip = ipaddress.ip_address(indicator)

            if ip.is_global:
                findings.append({
                    "indicator": indicator,
                    "type": "IP",
                    "status": "Public IP",
                    "source": "Local IP classification",
                    "reputation": "Unknown"
                })
            else:
                findings.append({
                    "indicator": indicator,
                    "type": "IP",
                    "status": "Non-public IP",
                    "source": "Local IP classification",
                    "reputation": "Unknown"
                })

            continue

        except ValueError:
            pass

        # Check whether indicator is a URL
        parsed = urlparse(indicator)

        if parsed.scheme in ["http", "https"] and parsed.hostname:
            findings.append({
                "indicator": indicator,
                "type": "URL",
                "status": "URL detected",
                "source": "Local URL inspection",
                "reputation": "Unknown"
            })

        else:
            findings.append({
                "indicator": indicator,
                "type": "Unknown",
                "status": "Unrecognized indicator",
                "source": "Local inspection",
                "reputation": "Unknown"
            })

    return findings