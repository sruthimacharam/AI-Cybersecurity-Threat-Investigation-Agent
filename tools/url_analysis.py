from urllib.parse import urlparse
import ipaddress


def analyze_url(url):

    result = []

    parsed_url = urlparse(url)
    domain = parsed_url.hostname

    if not domain:
        return ["Invalid URL or missing domain."]

    # Check 1: HTTP instead of HTTPS
    if parsed_url.scheme.lower() == "http":
        result.append("Uses HTTP instead of HTTPS.")

    # Check 2: IP address used as domain
    try:
        ipaddress.ip_address(domain)
        result.append("URL uses an IP address instead of a domain name.")
    except ValueError:
        pass

    # Check 3: Suspicious @ symbol
    if "@" in url:
        result.append("URL contains an @ symbol.")

    # Check 4: Unusually long URL
    if len(url) > 100:
        result.append("URL is unusually long.")

    # Check 5: Suspicious words in URL
    suspicious_words = [
        "login", "verify", "update",
        "password", "account", "secure"
    ]

    for word in suspicious_words:
        if word in url.lower():
            result.append(f"Contains suspicious keyword: {word}")

    if not result:
        result.append("No obvious suspicious URL patterns detected.")

    return result