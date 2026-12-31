
from pathlib import Path

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter


BASE_DIR = Path(__file__).resolve().parent.parent

KNOWLEDGE_FILE = BASE_DIR / "data" / "cybersecurity_knowledge.txt"
DATABASE_DIR = BASE_DIR / "database" / "chroma_db"


def create_knowledge_base():

    # 1. Read cybersecurity knowledge
    if not KNOWLEDGE_FILE.exists():
        raise FileNotFoundError(
            f"Knowledge file not found: {KNOWLEDGE_FILE}"
        )

    with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
        text = file.read()

    # 2. Split text into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.create_documents([text])

    # 3. Initialize local Ollama embeddings
    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    # 4. Create ChromaDB storage
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    vector_store = Chroma(
        collection_name="cybersecurity_knowledge",
        embedding_function=embeddings,
        persist_directory=str(DATABASE_DIR)
    )

    # 5. Remove old records to avoid duplicates
    existing_ids = vector_store.get().get("ids", [])

    if existing_ids:
        vector_store.delete(ids=existing_ids)

    # 6. Store new document embeddings
    vector_store.add_documents(chunks)

    print("Cybersecurity knowledge base created successfully!")
    print(f"Total chunks stored: {len(chunks)}")

    return vector_store
