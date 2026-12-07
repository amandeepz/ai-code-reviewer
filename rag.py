
from pathlib import Path
import re

import chromadb
from ollama_config import client as ollama_client


# ---------------- CONFIGURATION ----------------

BASE_DIR = Path(__file__).resolve().parent

GUIDELINES_FILE = (
    BASE_DIR / "knowledge_base" / "coding_guidelines.md"
)

CHROMA_PATH = BASE_DIR / "chroma_db"

COLLECTION_NAME = "code_review_guidelines"

EMBEDDING_MODEL = "embeddinggemma"


# ---------------- CHUNKING ----------------



def chunk_text(text):
    """
    Split Markdown content into meaningful sections.

    Each heading and its corresponding content
    will be stored together as one chunk.
    """

    # Remove accidental backslashes before Markdown headings.
    text = re.sub(r"(?m)^\\(?=#)", "", text)

    # Split before every second-level heading.
    sections = re.split(
        r"(?m)(?=^##\s+)",
        text.strip()
    )

    chunks = []

    for section in sections:

        section = section.strip()

        if not section:
            continue

        lines = [
            line.strip()
            for line in section.splitlines()
            if line.strip()
        ]

        # Ignore the main document title.
        if len(lines) == 1 and lines[0].startswith("# "):
            continue

        chunks.append("\n".join(lines))

    return chunks



# ---------------- EMBEDDING GENERATION ----------------

def generate_embeddings(texts):
    """
    Convert input text into vector embeddings using Ollama.
    """

    if not texts:
        return []

    response = ollama_client.embed(
    model=EMBEDDING_MODEL,
    input=texts,
    keep_alive=0
)

    embeddings = response["embeddings"]

    if len(embeddings) != len(texts):
        raise RuntimeError(
            "Embedding count does not match input count."
        )

    return embeddings


# ---------------- CHROMADB CONNECTION ----------------

def get_collection():
    """
    Create or connect to a persistent ChromaDB collection.
    """

    client = chromadb.PersistentClient(
        path=str(CHROMA_PATH)
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
        embedding_function=None
    )

    return collection


# ---------------- DOCUMENT INDEXING ----------------

def index_guidelines():

    if not GUIDELINES_FILE.exists():
        raise FileNotFoundError(
            f"Guidelines file not found: {GUIDELINES_FILE}"
        )

    text = GUIDELINES_FILE.read_text(
        encoding="utf-8"
    )

    chunks = chunk_text(text)

    if not chunks:
        raise ValueError("No document chunks found.")

    print(f"Chunks created: {len(chunks)}")

    # Generate vectors for every document chunk.
    embeddings = generate_embeddings(chunks)

    collection = get_collection()

    # Remove previously indexed records from this source.
    existing = collection.get(
        where={"source": GUIDELINES_FILE.name},
        include=["metadatas"]
    )

    if existing["ids"]:
        collection.delete(ids=existing["ids"])

    # Generate unique IDs for the chunks.
    ids = [
        f"guideline-{i:04d}"
        for i in range(len(chunks))
    ]

    # Attach source information to every chunk.
    metadatas = [
        {
            "source": GUIDELINES_FILE.name,
            "chunk_index": i
        }
        for i in range(len(chunks))
    ]

    # Store documents, vectors and metadata.
    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("\nIndexing completed successfully!")

    print("Total records stored:", collection.count())


# ---------------- SEMANTIC RETRIEVAL ----------------

def retrieve_guidelines(query, top_k=3):
    """
    Retrieve the most relevant coding guidelines for a query.
    """

    collection = get_collection()

    total_records = collection.count()

    if total_records == 0:
        raise RuntimeError(
            "Knowledge base is empty. Run python rag.py first."
        )

    # Convert query into an embedding.
    query_embedding = generate_embeddings([query])[0]

    # Search the vector database.
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total_records),
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    documents = results["documents"][0] or []
    metadatas = results["metadatas"][0] or []
    distances = results["distances"][0] or []

    retrieved_guidelines = []

    for document, metadata, distance in zip(
        documents,
        metadatas,
        distances
    ):

        retrieved_guidelines.append({
            "document": document,
            "source": metadata["source"],
            "chunk_index": metadata["chunk_index"],
            "distance": float(distance)
        })

    return retrieved_guidelines


# ---------------- TESTING ----------------

if __name__ == "__main__":

    # Step 1: Index the knowledge base.
    index_guidelines()

    # Step 2: Test semantic retrieval.
    query = (
        "How can I prevent a program from crashing "
        "when a denominator is zero?"
    )

    print("\nSearching for relevant guidelines...")

    matches = retrieve_guidelines(query, top_k=3)

    # Step 3: Display search results.
    for i, match in enumerate(matches, start=1):

        print(f"\nResult {i}")
        print("Source:", match["source"])
        print("Chunk:", match["chunk_index"])
        print("Cosine distance:", round(match["distance"], 4))
        print("Content:", match["document"])

        print("-" * 60)
