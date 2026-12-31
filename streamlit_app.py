
import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000/investigate"


st.set_page_config(
    page_title="AI Cybersecurity Investigation Agent",
    page_icon="🛡️",
    layout="wide"
)


st.title("🛡️ AI Cybersecurity Threat Investigation Agent")

st.write(
    "Analyze suspicious emails using AI, RAG, "
    "threat analysis and MITRE ATT&CK mapping."
)

st.divider()

st.subheader("Email Investigation")

email_content = st.text_area(
    "Paste the suspicious email here:",
    height=250,
    placeholder="Paste your complete email content..."
)

if st.button("Investigate Email", type="primary"):

    if not email_content.strip():
        st.warning("Please enter an email before investigating.")

    else:

        with st.spinner("Investigating email... Please wait."):

            try:

                response = requests.post(
                    API_URL,
                    json={"email_content": email_content},
                    timeout=600
                )

                response.raise_for_status()

                result = response.json()

                st.success("Investigation completed successfully!")

                report = result["investigation_report"]

                st.subheader("Investigation Report")

                st.markdown(report)

                st.download_button(
                    label="Download Investigation Report",
                    data=report,
                    file_name="cybersecurity_investigation.txt",
                    mime="text/plain"
                )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to FastAPI. "
                    "Please start the API server first."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "Investigation timed out. "
                    "Check whether Ollama is running."
                )

            except requests.exceptions.RequestException as error:

                st.error(f"API request failed: {error}")

st.divider()

st.caption(
    "AI Cybersecurity Threat Investigation Agent | "
    "Local AI-powered security analysis"
)
