from agents.threat_analysis_agent import analyze_threat

sample_email = """
Subject: Urgent! Your bank account will be blocked.

Dear Customer,

Your account will be suspended today.
Click the link below to verify your account immediately.

http://example-suspicious-login.com

Suspicious server IP: 8.8.8.8

Regards,
Bank Security Team
"""

result = analyze_threat(sample_email)

print("\n===== COMPLETE THREAT INVESTIGATION REPORT =====")
print(result)