
import csv
import os
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool


# 1. Load environment variables and LLM
load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)


# 2. Save approved or declined healthcare requests
def save_healthcare_request(
    request: dict,
    path: str = "data/healthcare_requests.csv"
) -> None:
    """Save an approved or declined healthcare request."""

    os.makedirs("data", exist_ok=True)

    is_new = not os.path.exists(path)

    fieldnames = [
        "name",
        "request_type",
        "request_summary",
        "preferred_date",
        "approval_status"
    ]

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        if is_new:
            writer.writeheader()

        writer.writerow(request)


# 3. Healthcare RAG document database
BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "healthcare_docs"

client = chromadb.PersistentClient(
    path=str(BASE_DIR / "data" / "healthcare_chroma")
)

healthcare_collection = client.get_or_create_collection(
    name="healthcare_reference"
)


# 4. Load and split healthcare documents
def load_healthcare_documents():
    """Load text and Markdown healthcare documents into ChromaDB."""

    documents = []
    ids = []
    metadatas = []

    DOCS_DIR.mkdir(exist_ok=True)

    for file_path in DOCS_DIR.glob("*"):
        if file_path.suffix.lower() not in [".txt", ".md"]:
            continue

        text = file_path.read_text(encoding="utf-8").strip()

        if not text:
            continue

        # Split documents into overlapping chunks
        chunk_size = 1000
        overlap = 200

        for i, start in enumerate(range(0, len(text), chunk_size - overlap)):
            chunk = text[start:start + chunk_size]

            if chunk.strip():
                documents.append(chunk)
                ids.append(f"{file_path.stem}-{i}")
                metadatas.append({"source": file_path.name})

    if documents:
        healthcare_collection.upsert(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )


load_healthcare_documents()


# 5. Healthcare document search tool
@tool
def search_healthcare_docs(question: str) -> str:
    """Search trusted healthcare reference documents for relevant information.

    Args:
        question: The user's general healthcare question.
    """

    total = healthcare_collection.count()

    if total == 0:
        return (
            "No healthcare reference documents are available. "
            "Do not invent information or claim that documents were consulted."
        )

    results = healthcare_collection.query(
        query_texts=[question],
        n_results=min(3, total)
    )

    output = []

    for document, metadata in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):
        output.append(
            f"Source: {metadata['source']}\n"
            f"Information: {document}"
        )

    return "\n\n".join(output)
