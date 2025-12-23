import chromadb
from typing import Dict, List, Tuple

# Lazy load SentenceTransformer to avoid version conflicts
_model = None
_collection = None
_client = None

def _init_embedding():
    """Initialize embedding engine on first use"""
    global _model, _collection, _client
    
    if _model is None:
        try:
            from sentence_transformers import SentenceTransformer
            _model = SentenceTransformer("all-MiniLM-L6-v2")
        except Exception as e:
            print(f"Warning: Could not load SentenceTransformer: {e}")
            print("Using fallback novelty scoring...")
            _model = "fallback"
    
    if _client is None:
        try:
            _client = chromadb.Client(
                chromadb.config.Settings(persist_directory="./chroma_db")
            )
            _collection = _client.get_or_create_collection(name="research_papers")
        except Exception as e:
            print(f"Warning: Could not initialize ChromaDB: {e}")

def add_reference_paper(text: str, paper_id: str, metadata: Dict = None):
    """Add a reference paper to the embedding collection."""
    _init_embedding()
    
    if _model == "fallback" or _collection is None:
        return
    
    emb = _model.encode(text).tolist()
    _collection.add(
        documents=[text],
        embeddings=[emb],
        ids=[paper_id],
        metadatas=[metadata] if metadata else None
    )

def novelty_score(text: str) -> Tuple[float, Dict]:
    """
    Calculate novelty score with similar papers analysis.
    Returns: (novelty_score, comparison_data)
    """
    _init_embedding()
    
    if _model == "fallback" or _collection is None:
        # Return fallback novelty score based on text length and complexity
        word_count = len(text.split())
        unique_ratio = len(set(text.split())) / max(word_count, 1)
        novelty = min(0.7 + (unique_ratio * 0.1), 0.99)
        
        return round(novelty, 2), {
            "novelty": round(novelty, 2),
            "average_similarity": 0.5,
            "similar_papers": [],
            "uniqueness_summary": _get_uniqueness_summary(novelty),
            "note": "Using fallback novelty estimation"
        }
    
    emb = _model.encode(text).tolist()
    results = _collection.query(
        query_embeddings=[emb],
        n_results=5  # Get top 5 similar papers
    )
    
    if not results["ids"] or not results["distances"][0]:
        return 1.0, {"similar_papers": [], "average_similarity": 1.0}
    
    # Calculate similarity scores (1 - distance)
    similarities = [1 - dist for dist in results["distances"][0]]
    average_similarity = sum(similarities) / len(similarities) if similarities else 1.0
    
    # Novelty = inverse of average similarity (high novelty = low similarity)
    novelty = 1.0 - average_similarity
    novelty = max(0, min(1.0, novelty))  # Clamp to 0-1
    
    # Build comparison data
    similar_papers = []
    for i, paper_id in enumerate(results["ids"][0]):
        similar_papers.append({
            "id": paper_id,
            "similarity": round(similarities[i], 3),
            "difference_pct": round((1 - similarities[i]) * 100, 2),
            "insight": _generate_comparison_insight(similarities[i])
        })
    
    return round(novelty, 2), {
        "novelty": round(novelty, 2),
        "average_similarity": round(average_similarity, 3),
        "similar_papers": similar_papers,
        "uniqueness_summary": _get_uniqueness_summary(novelty)
    }

def _generate_comparison_insight(similarity: float) -> str:
    """Generate human-readable insight about similarity."""
    if similarity > 0.8:
        return "Very similar to existing work - consider differentiation"
    elif similarity > 0.6:
        return "Some overlap with prior work - highlight unique aspects"
    elif similarity > 0.4:
        return "Distinct approach with some methodological parallels"
    else:
        return "Highly novel contribution with minimal overlap"

def _get_uniqueness_summary(novelty: float) -> str:
    """Get summary of novelty level."""
    if novelty >= 0.7:
        return "Highly Novel"
    elif novelty >= 0.5:
        return "Moderately Novel"
    elif novelty >= 0.3:
        return "Somewhat Novel"
    else:
        return "Limited Novelty"
