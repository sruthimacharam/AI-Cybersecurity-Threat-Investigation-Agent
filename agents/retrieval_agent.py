
from pathlib import Path

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = BASE_DIR / "database" / "chroma_db"


def retrieve_knowledge(query, k=3):

    # Load the existing embedding model
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    # Connect to existing ChromaDB
    vector_store = Chroma(
        collection_name="cybersecurity_knowledge",
        embedding_function=embeddings,
        persist_directory=str(DATABASE_DIR)
    )

    # Retrieve relevant knowledge
    results = vector_store.similarity_search(
        query,
        k=k
    )

    return [document.page_content for document in results]
