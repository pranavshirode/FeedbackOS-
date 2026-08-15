"""
FeedbackOS — ChromaDB Vector Store
Semantic similarity search for duplicate detection and feature lookup.
Uses sentence-transformers/all-MiniLM-L6-v2 locally (no API cost).
"""
import chromadb
from backend.config import CHROMA_DB_PATH

_client = None
_collection = None


def get_collection():
    """Get or create the ChromaDB collection (singleton)."""
    global _client, _collection
    if _collection is None:
        _client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
        _collection = _client.get_or_create_collection(
            name="feedback_requests",
            metadata={"hnsw:space": "cosine"}
        )
    return _collection


def init_vector_db():
    """Initialize ChromaDB. Called on startup."""
    get_collection()


def upsert_feature(request_id: str, text: str, metadata: dict = None):
    """Add or update a feature request embedding."""
    collection = get_collection()
    meta = metadata or {}
    # ChromaDB metadata values must be str, int, float, or bool
    clean_meta = {}
    for k, v in meta.items():
        if v is None:
            clean_meta[k] = ""
        elif isinstance(v, bool):
            clean_meta[k] = v
        elif isinstance(v, (int, float)):
            clean_meta[k] = v
        else:
            clean_meta[k] = str(v)

    collection.upsert(
        ids=[request_id],
        documents=[text],
        metadatas=[clean_meta]
    )


def search_similar(query: str, n_results: int = 5):
    """
    Search for semantically similar feature requests.
    Returns list of dicts with: id, document, metadata, distance.
    ChromaDB cosine distance: 0 = identical, 2 = opposite.
    We convert to similarity: similarity = 1 - (distance / 2).
    """
    collection = get_collection()

    # Don't search if collection is empty
    if collection.count() == 0:
        return []

    actual_n = min(n_results, collection.count())
    results = collection.query(
        query_texts=[query],
        n_results=actual_n
    )

    matches = []
    if results and results["ids"] and results["ids"][0]:
        for i in range(len(results["ids"][0])):
            distance = results["distances"][0][i] if results["distances"] else 0
            similarity = 1 - (distance / 2)
            matches.append({
                "request_id": results["ids"][0][i],
                "document": results["documents"][0][i] if results["documents"] else "",
                "metadata": results["metadatas"][0][i] if results["metadatas"] else {},
                "distance": distance,
                "similarity": round(similarity, 4),
            })

    return matches


def delete_feature(request_id: str):
    """Remove a feature request from the vector store."""
    collection = get_collection()
    try:
        collection.delete(ids=[request_id])
    except Exception:
        pass


def get_count():
    """Return number of documents in the collection."""
    return get_collection().count()
