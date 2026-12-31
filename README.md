<<<<<<< HEAD

# AI Cybersecurity Threat Investigation Agent

An AI-powered cybersecurity investigation system that analyzes suspicious emails, identifies potential phishing indicators, assesses risk, maps findings to MITRE ATT&CK techniques, and generates investigation reports.

## Project Overview

The AI Cybersecurity Threat Investigation Agent combines rule-based security analysis, Retrieval-Augmented Generation (RAG), and a locally hosted Large Language Model (LLM).

It helps investigate suspicious emails by examining email content, URLs, and IP addresses.

## Key Features

- Email phishing indicator detection
- Suspicious URL analysis
- IP address classification
- Threat indicator classification
- Automated risk assessment
- MITRE ATT&CK technique mapping
- RAG-based cybersecurity knowledge retrieval
- Local LLM-powered investigation reports
- JSON and TXT report generation
- FastAPI backend
- Streamlit user interface

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| LangChain | LLM integration |
| Ollama | Local LLM execution |
| Llama 3.2 | Investigation report generation |
| Nomic Embed Text | Text embeddings |
| ChromaDB | Vector database |
| FastAPI | Backend API |
| Streamlit | Frontend |
| MITRE ATT&CK | Threat technique mapping |

## System Architecture

1. User submits suspicious email.
2. Email analysis module detects phishing indicators.
3. URL analysis module checks suspicious URL patterns.
4. IP analysis module classifies IP addresses.
5. Threat intelligence module classifies indicators locally.
6. Risk assessment module calculates a risk score.
7. MITRE mapping module identifies potential techniques.
8. RAG retrieves relevant cybersecurity knowledge.
9. Llama 3.2 generates an investigation report.
10. Reports are exported as JSON and TXT files.

## Project Structure

```text
AI_Cybersecurity_Threat_Investigation_Agent/
│
├── agents/
│   ├── email_analysis_agent.py
│   ├── threat_intelligence_agent.py
│   ├── risk_assessment_agent.py
│   ├── threat_analysis_agent.py
│   ├── mitre_mapping_agent.py
│   ├── report_export_agent.py
│   ├── investigation_orchestrator.py
│   ├── knowledge_base.py
│   ├── retrieval_agent.py
│   └── llm_config.py
│
├── tools/
│   ├── url_analysis.py
│   └── ip_analysis.py
│
├── data/
│   └── cybersecurity_knowledge.txt
│
├── database/
│   └── chroma_db/
│
├── reports/
│
├── tests/
│   └── test_agents.py
│
├── api.py
├── streamlit_app.py
├── main.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_Cybersecurity_Threat_Investigation_Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Install Ollama and pull the required models:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

### 5. Build the knowledge base

Run the knowledge base creation script:

```bash
python -c "from agents.knowledge_base import create_knowledge_base; create_knowledge_base()"
```

## Running the Application

### Start the FastAPI backend

```bash
uvicorn api:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### Start the Streamlit frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run streamlit_app.py
```

### Run automated tests

```bash
python -m unittest discover -s tests -v
```

## API Endpoint

### POST /investigate

Example request:

```json
{
  "email_content": "Urgent! Verify your account immediately."
}
```

The API returns an investigation report and generates JSON and TXT report files.

## Current Limitations

- Threat reputation is not yet verified through external threat intelligence services.
- URL checks are based on local patterns, not live website analysis.
- Public IP classification does not establish malicious activity.
- Risk scores use initial project-specific heuristic weights.
- MITRE ATT&CK mappings are potential associations, not confirmed attack classifications.
- The analysis pipeline is modular and orchestrated; it does not yet consist of independent autonomous agents.

## Future Improvements

- External threat intelligence API integration
- Domain and file hash reputation checks
- PDF investigation report generation
- Improved risk scoring
- More comprehensive MITRE ATT&CK mapping
- Advanced agent tool-calling workflows
- Deployment to a cloud platform

## Application Demo

The following screenshot shows the Streamlit interface
and the generated cybersecurity investigation report.

![Cybersecurity Investigation Demo](screenshots/investigation_demo.png)

## Disclaimer

This project is intended for educational and defensive cybersecurity investigation purposes. Its findings are preliminary and should not replace professional security investigation or incident response procedures.

## Author

Sruthi Reddy
=======
# AI-Cybersecurity-Threat-Investigation-Agent
>>>>>>> origin/main
