"""AI embedding generation for semantic search.

Provides hybrid search combining semantic vector similarity with keyword matching.
Embeddings are cached to disk for fast retrieval on subsequent searches.
"""

import os
import json
import pickle
import numpy as np
from typing import List, Tuple, Optional, Dict, Any
from sqlalchemy.orm import Session
from pathlib import Path

# Embedding configuration
EMBEDDING_CACHE_DIR = Path(os.getenv("EMBEDDING_CACHE_DIR", "backend/embeddings_cache"))
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")


class EmbeddingService:
    """Service for generating and managing book embeddings with disk caching."""

    def __init__(self, db: Session):
        self.db = db
        self.model = None
        self.embeddings: Dict[int, np.ndarray] = {}
        self._load_cache()

    def _load_model(self):
        """Load the sentence transformer model."""
        if self.model is None:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer(EMBEDDING_MODEL)
        return self.model

    def _load_cache(self):
        """Load cached embeddings from disk."""
        cache_file = EMBEDDING_CACHE_DIR / "embeddings.pkl"
        if cache_file.exists():
            try:
                with open(cache_file, "rb") as f:
                    self.embeddings = pickle.load(f)
            except Exception:
                self.embeddings = {}

    def _save_cache(self):
        """Save embeddings to disk."""
        EMBEDDING_CACHE_DIR.mkdir(parents=True, exist_ok=True)
        cache_file = EMBEDDING_CACHE_DIR / "embeddings.pkl"
        with open(cache_file, "wb") as f:
            pickle.dump(self.embeddings, f)

    def _get_or_generate_embedding(self, book_id: int, book) -> np.ndarray:
        """Get cached embedding or generate a new one."""
        if book_id in self.embeddings:
            return self.embeddings[book_id]

        # Build text for embedding
        parts = [book.title] if book.title else []
        if book.description:
            parts.append(book.description)
        parts.extend(cat.name for cat in book.categories)
        parts.extend(auth.name for auth in book.authors)

        combined_text = " ".join(parts) if parts else book.title or ""

        if combined_text:
            model = self._load_model()
            embedding = model.encode(combined_text, convert_to_numpy=True)
            self.embeddings[book_id] = embedding
        else:
            self.embeddings[book_id] = np.zeros(384)  # MiniLM-L6 size

        return self.embeddings[book_id]

    def ensure_embeddings_generated(self) -> int:
        """Generate embeddings for all books. Returns count."""
        from app import models

        books = self.db.query(models.Book).all()
        for book in books:
            if book.id not in self.embeddings:
                self._get_or_generate_embedding(book.id, book)

        self._save_cache()
        return len(self.embeddings)

    def get_book_embedding(self, book_id: int) -> np.ndarray:
        """Get embedding for a specific book."""
        from app import models

        if book_id not in self.embeddings:
            book = self.db.query(models.Book).filter(models.Book.id == book_id).first()
            if book:
                self._get_or_generate_embedding(book_id, book)

        return self.embeddings.get(book_id, np.zeros(384))

    def cosine_similarity(self, a: np.ndarray, b: np.ndarray) -> float:
        """Calculate cosine similarity between two vectors."""
        if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
            return 0.0
        return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

    def search_similar(self, query: str, limit: int = 10,
                       keyword_weight: float = 0.3) -> List[Tuple[int, float]]:
        """Search for books similar to query using hybrid approach.

        Returns list of (book_id, score) tuples sorted by relevance.
        """
        from app import models

        # Generate query embedding
        model = self._load_model()
        query_embedding = model.encode(query, convert_to_numpy=True)

        # Get all books with embeddings
        books = self.db.query(models.Book).all()

        results = []
        for book in books:
            book_embedding = self._get_or_generate_embedding(book.id, book)

            # Calculate semantic similarity
            semantic_score = self.cosine_similarity(query_embedding, book_embedding)

            # Calculate keyword score
            keyword_score = 0.0
            query_lower = query.lower()
            if book.title and query_lower in book.title.lower():
                keyword_score = 0.5
            elif book.title:
                title_words = set(book.title.lower().split())
                query_words = set(query_lower.split())
                keyword_score = len(title_words & query_words) / len(title_words | query_words) if (title_words | query_words) else 0

            # Combined score (weighted hybrid)
            combined_score = (1 - keyword_weight) * semantic_score + keyword_weight * keyword_score
            results.append((book.id, combined_score))

        # Sort by score descending
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:limit]


def search_books(db: Session, query: str, limit: int = 50,
                 availability_filter: Optional[str] = None) -> List[Any]:
    """Hybrid search combining semantic similarity with filters.

    This is the main search function used by the API.
    """
    from app import models
    from sqlalchemy import or_

    if not query:
        return []

    # Get embedding service
    emb_service = EmbeddingService(db)

    # Generate query embedding
    model = emb_service._load_model()
    query_embedding = model.encode(query, convert_to_numpy=True)

    # Build keyword search condition
    search_pattern = f"%{query}%"
    keyword_conditions = [
        models.Book.title.ilike(search_pattern),
    ]
    if models.Book.description:
        keyword_conditions.append(models.Book.description.ilike(search_pattern))

    # Build base query
    query_builder = db.query(models.Book)

    # Add availability filter if specified
    if availability_filter:
        query_builder = query_builder.filter(models.Book.availability == availability_filter)

    # Search strategy: First try semantic search, then keyword fallback
    all_books = query_builder.all()

    # Calculate semantic scores
    scored_books = []
    for book in all_books:
        # Get embedding
        book_embedding = emb_service._get_or_generate_embedding(book.id, book)
        semantic_score = emb_service.cosine_similarity(query_embedding, book_embedding)

        # Keyword bonus
        keyword_bonus = 0.0
        for condition in keyword_conditions:
            if condition.lower().startswith("title.ilike"):
                if query.lower() in book.title.lower():
                    keyword_bonus = 0.3
                    break

        final_score = semantic_score + keyword_bonus
        scored_books.append((book, final_score))

    # Sort by score
    scored_books.sort(key=lambda x: x[1], reverse=True)

    # Return top results
    return [book for book, score in scored_books[:limit]]