"""AI Library Assistant router for catalogue-based queries."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models
from app.search_engine import EmbeddingService

router = APIRouter(prefix="/api/assistant", tags=["assistant"])


# Topic keywords for query understanding
TOPIC_KEYWORDS = {
    "python": ["Python Programming", "Learn Python", "Python for Beginners", "Coding in Python"],
    "java": ["Java Programming", "Java for Beginners", "Core Java"],
    "javascript": ["JavaScript", "Web Development", "React", "Node.js"],
    "machine learning": ["Machine Learning", "Deep Learning", "AI", "Neural Networks"],
    "artificial intelligence": ["Artificial Intelligence", "Machine Learning"],
    "data science": ["Data Science", "Data Analysis", "Statistics", "Pandas"],
    "web development": ["Web Development", "HTML", "CSS", "JavaScript", "React"],
    "programming": ["Programming Fundamentals", "Learn to Code", "Python", "Java"],
    "database": ["Database", "SQL", "MongoDB", "Database Systems"],
    "cybersecurity": ["Cybersecurity", "Security", "Network Security", "Encryption"],
    "math": ["Mathematics", "Calculus", "Statistics", "Linear Algebra"],
    "physics": ["Physics", "Modern Physics"],
    "chemistry": ["Chemistry", "Organic Chemistry"],
    "biology": ["Biology", "Molecular Biology"],
    "history": ["History", "World History"],
    "literature": ["Literature", "Classic Literature"],
    "business": ["Business", "Management", "Entrepreneurship"],
}


def extract_topics(query: str) -> List[str]:
    """Extract relevant topics from user query."""
    query_lower = query.lower()
    topics = []
    for keyword, related_terms in TOPIC_KEYWORDS.items():
        if keyword in query_lower:
            topics.extend(related_terms)
    return list(set(topics))


@router.get("/query")
async def assistant_query(
    q: str,
    db: Session = Depends(get_db)
):
    """Process natural language query and return grounded book results."""
    if not q or len(q.strip()) < 2:
        return {
            "query": q,
            "response": "Please ask a question about books in our library.",
            "books": [],
            "has_results": False
        }

    # Use semantic search for better results
    emb_service = EmbeddingService(db)

    # Generate query embedding
    query_embedding = emb_service._load_model().encode(q, convert_to_numpy=True)

    # Get all books
    all_books = db.query(models.Book).all()

    # Calculate semantic scores
    scored_books = []
    for book in all_books:
        book_embedding = emb_service._get_or_generate_embedding(book.id, book)
        semantic_score = emb_service.cosine_similarity(query_embedding, book_embedding)

        # Keyword bonus for title match
        keyword_bonus = 0.0
        if q.lower() in (book.title or "").lower():
            keyword_bonus = 0.3

        final_score = semantic_score + keyword_bonus
        if final_score > 0.1:
            scored_books.append((book, final_score))

    # Sort by score descending
    scored_books.sort(key=lambda x: x[1], reverse=True)
    search_results = [b for b, s in scored_books[:10]]

    # Build grounded response
    if search_results:
        response_text = f"""I found {len(search_results)} book(s) that match your query about "{q}":

"""
        for book in search_results[:3]:
            response_text += f"**{book.title}**"
            if book.authors:
                response_text += f" by {', '.join(a.name for a in book.authors)}"
            response_text += f"\n  • Availability: {book.availability}"
            if book.categories:
                response_text += f"\n  • Categories: {', '.join(c.name for c in book.categories)}"
            response_text += "\n\n"

        response_text += "Would you like more details about any of these books?"

        return {
            "query": q,
            "response": response_text,
            "books": [
                {
                    "id": b.id,
                    "title": b.title,
                    "authors": [a.name for a in b.authors],
                    "availability": b.availability,
                    "is_sample": b.is_sample
                }
                for b in search_results[:5]
            ],
            "has_results": True
        }

    # No results found - grounded response
    total_books = db.query(models.Book).count()
    return {
        "query": q,
        "response": f"""I searched our library catalogue for books related to "{q}" but found no matches.

Our AI has only access to the {total_books} sample records currently in the system. The catalogue covers:
- Computer Science & Programming
- Mathematics & Physics
- Biology & Chemistry
- Business & Literature
- History & more

Try rephrasing your query with different keywords, or let me know if you're looking for something specific I can help search for.

Note: Our sample records are clearly marked with "Sample record" badges and are fictional examples for demonstration purposes.
""",
        "books": [],
        "has_results": False
    }