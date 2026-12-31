# 🛡️ AI Cybersecurity Threat Investigation Agent

An AI-assisted cybersecurity investigation system that analyzes suspicious emails, identifies potential phishing indicators, assesses risk and generates detailed investigation reports using Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG).

## 📌 Project Overview

The **AI Cybersecurity Threat Investigation Agent** is a Python-based application designed to assist in investigating suspicious emails.

It combines rule-based security analysis, RAG-based knowledge retrieval and locally hosted LLMs to generate structured cybersecurity investigation reports.

The application provides a Streamlit interface for users and a FastAPI backend for processing investigation requests.

## ✨ Key Features

- **Email Analysis:** Detects suspicious indicators such as urgency, generic greetings and requests for sensitive information.
- **URL Analysis:** Identifies potentially suspicious URL patterns, including HTTP usage and suspicious keywords.
- **IP Address Analysis:** Classifies IP addresses as public, private, loopback or other address types.
- **Threat Intelligence Classification:** Identifies URL and IP indicators using local classification.
- **Risk Assessment:** Calculates a heuristic risk score and categorizes the result as Low, Medium or High.
- **MITRE ATT&CK Mapping:** Maps potential phishing-related findings to relevant MITRE ATT&CK techniques.
- **RAG Integration:** Retrieves relevant cybersecurity knowledge using ChromaDB and Ollama embeddings.
- **LLM-Powered Investigation:** Uses a locally hosted Llama 3.2 model to generate investigation reports.
- **Report Generation:** Exports investigation results in JSON and TXT formats.
- **Interactive Interface:** Provides a Streamlit frontend for submitting suspicious emails and viewing reports.
- **REST API:** Uses FastAPI to process investigation requests.

## 🧰 Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM | Llama 3.2 |
| LLM Runtime | Ollama |
| AI Framework | LangChain |
| RAG | Retrieval-Augmented Generation |
| Vector Database | ChromaDB |
| Embeddings | nomic-embed-text |
| Backend | FastAPI |
| Frontend | Streamlit |
| API Testing | FastAPI Swagger UI |
| Unit Testing | Python unittest |

## 🏗️ Project Architecture

The application follows a modular investigation workflow.

1. User submits a suspicious email through the Streamlit interface.
2. FastAPI receives the investigation request.
3. Email Analysis identifies suspicious email indicators.
4. URL and IP Analysis modules inspect extracted indicators.
5. Threat Intelligence classifies the indicators locally.
6. Risk Assessment calculates a risk score.
7. MITRE Mapping identifies potential ATT&CK techniques.
8. The Retrieval Agent retrieves relevant cybersecurity knowledge from ChromaDB.
9. The locally hosted Llama 3.2 model generates an investigation report.
10. The Report Export module saves results in JSON and TXT formats.

## 📂 Project Structure

```text
AI-Cybersecurity-Threat-Investigation-Agent/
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
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sruthimacharam/AI-Cybersecurity-Threat-Investigation-Agent.git
```

### 2. Navigate to the project directory

```bash
cd AI-Cybersecurity-Threat-Investigation-Agent
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and configure Ollama

Download Ollama:

https://ollama.com/

Pull the required models:

```bash
ollama pull llama3.2
```

```bash
ollama pull nomic-embed-text
```

Ensure Ollama is running before starting the application.

## 🚀 Running the Application

### Step 1: Create the cybersecurity knowledge base

Run this command from the project root:

```bash
python -c "from agents.knowledge_base import create_knowledge_base; create_knowledge_base()"
```

This process:
- Reads the cybersecurity knowledge file.
- Splits the content into smaller chunks.
- Generates embeddings using Ollama.
- Stores the embeddings in ChromaDB.

### Step 2: Start the FastAPI backend

```bash
uvicorn api:app --reload
```

API URL:

http://127.0.0.1:8000

Swagger documentation:

http://127.0.0.1:8000/docs

### Step 3: Start the Streamlit frontend

Open another terminal, activate the virtual environment and run:

```bash
streamlit run streamlit_app.py
```

Open the local Streamlit URL displayed in your terminal, usually:

http://localhost:8501

## 🔍 API Usage

**Endpoint:**

```text
POST /investigate
```

**Request Body:**

```json
{
  "email_content": "Urgent! Your account will be suspended today. Please verify your account immediately."
}
```

The API processes the email and returns the investigation status and generated report.

## 🧪 Testing

Run automated unit tests using:

```bash
python -m unittest discover -s tests -v
```

The test suite covers:

- Email analysis
- URL analysis
- IP address analysis
- MITRE ATT&CK mapping
- Risk assessment

## 📊 Sample Investigation Output

The application generates a structured report containing:

- Email legitimacy assessment
- Possible threat type
- Suspicious indicators and evidence
- URL and IP analysis
- Potential MITRE ATT&CK mappings
- Risk score and risk level
- Recommended security actions

Investigation reports are exported to the `reports/` directory in JSON and TXT formats.

## ⚠️ Limitations

- Threat intelligence currently uses local indicator classification and does not integrate external reputation feeds.
- Public IP classification does not establish whether an IP address is malicious.
- URL inspection uses local heuristic checks and does not verify website reputation.
- Risk scores are based on custom heuristic rules and are not standardized security ratings.
- MITRE ATT&CK mappings represent potential technique matches, not confirmed attack activity.
- LLM-generated reports should be reviewed before being used for real security decisions.



## Project Screenshot

![Investigation Demo](Screenshots/investigation_demo.png)

## 🔮 Future Enhancements

- Integration with external threat intelligence APIs.
- Domain and file hash reputation analysis.
- Enhanced phishing detection using machine learning.
- PDF report generation.
- Improved risk scoring and evidence correlation.
- Expanded MITRE ATT&CK technique coverage.
- Additional automated security investigation capabilities.

## 👩‍💻 Author

**Sruthi Reddy**

GitHub: [@sruthimacharam](https://github.com/sruthimacharam)

Project Repository: [AI Cybersecurity Threat Investigation Agent](https://github.com/sruthimacharam/AI-Cybersecurity-Threat-Investigation-Agent)

---

⭐ If you find this project interesting, feel free to explore the repository and its implementation.