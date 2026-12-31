
from agents.llm_config import get_llm
from agents.investigation_orchestrator import run_investigation
from agents.retrieval_agent import retrieve_knowledge
from agents.report_export_agent import export_report


def analyze_threat(email_content):

    # 1. Run investigation
    results = run_investigation(email_content)

    # 2. Retrieve cybersecurity knowledge
    knowledge = retrieve_knowledge(
        "Phishing indicators and email security response",
        k=2
    )

    knowledge_context = "\n\n".join(knowledge)

    # 3. Initialize LLM
    llm = get_llm()

    # 4. Prepare prompt
    prompt = f"""
You are a cybersecurity investigation analyst.

Analyze the email using the provided evidence.

EMAIL:
{email_content}

INVESTIGATION FINDINGS:
{results['email_findings']}
{results['url_findings']}
{results['ip_findings']}
{results['threat_intelligence']}

MITRE ATT&CK:
{results['mitre_attack']}

SECURITY KNOWLEDGE:
{knowledge_context}

VERIFIED RISK SCORE:
{results['risk_assessment']['risk_score']}

VERIFIED RISK LEVEL:
{results['risk_assessment']['risk_level']}

Write a report containing:
1. Email legitimacy assessment.
2. Possible threat type.
3. Suspicious indicators and evidence.
4. URL and IP analysis.
5. MITRE ATT&CK mapping.
6. Recommended security actions.

Rules:
- Never invent evidence.
- Unknown reputation does not mean malicious.
- A public IP alone does not prove malicious activity.
- Do not claim a link was clicked without evidence.
- MITRE mappings are potential matches, not confirmations.
- Preserve the verified risk score and risk level.
"""

    # 5. Generate analysis
    response = llm.invoke(prompt)

    final_report = f"""
{response.content}

========================================
VERIFIED INVESTIGATION RESULTS
========================================

RISK SCORE: {results['risk_assessment']['risk_score']}
RISK LEVEL: {results['risk_assessment']['risk_level']}

RISK REASONS:
{results['risk_assessment']['reasons']}

THREAT INTELLIGENCE:
{results['threat_intelligence']}

MITRE ATT&CK MAPPING:
{results['mitre_attack']}
"""

    # 6. Export reports
    report_paths = export_report(
        results,
        final_report
    )

    # 7. Return final output
    return f"""
{final_report}

========================================
EXPORTED REPORT FILES
========================================

JSON REPORT: {report_paths['json_report']}

TEXT REPORT: {report_paths['text_report']}
"""
