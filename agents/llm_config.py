
from langchain_ollama import ChatOllama


def get_llm():

    llm = ChatOllama(
        model="llama3.2",
        temperature=0,
        num_predict=500,
        num_ctx=4096,
        timeout=300
    )

    return llm
