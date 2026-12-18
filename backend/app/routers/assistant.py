"""AI Library Assistant router for catalogue-based queries."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models

router = APIRouter(prefix="/api/assistant", tags=["assistant"])


# Simple keyword-based assistant responses (no LLM API needed)
ASSISTANT_KEYWORDS = {
    "python": ["Python Programming", "Learn Python", "Python for Beginners"],
    "java": ["Java Programming", "Java for Beginners", "Core Java"],
    "javascript": ["JavaScript", "Web Development", "React"],
    "machine learning": ["Machine Learning", "Deep Learning", "AI"],
    "artificial intelligence": ["Artificial Intelligence", "Machine Learning"],
    "data science": ["Data Science", "Data Analysis", "Statistics"],
    "web development": ["Web Development", "HTML", "CSS", "JavaScript"],
    "programming": ["Programming Fundamentals", "Learn to Code", "Python"],
    "database": ["Database", "SQL", "MongoDB"],
    "cybersecurity": ["Cybersecurity", "Security", "Network Security"],
    "math": ["Mathematics", "Calculus", "Statistics", "Linear Algebra"],
    "physics": ["Physics", "Modern Physics"],
    "chemistry": ["Chemistry", "Organic Chemistry"],
    "biology": ["Biology", "Molecular Biology"],
    "history": ["History", "World History"],
    "literature": ["Literature", "Classic Literature"],
    "business": ["Business", "Management", "Entrepreneurship"],
}


def extract_keywords(query: str) -> List[str]:
    """Extract relevant keywords from user query."""
    query_lower = query.lower()
    keywords = []
    for keyword, related_terms in ASSISTANT_KEYWORDS.items():
        if keyword in query_lower:
            keywords.extend(related_terms)
    return list(set(keywords))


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

    # Search by title/description for keyword matches
    query_lower = q.lower()

    # Get keywords to search for
    search_terms = extract_keywords(q)

    # Build search query
    books_query = db.query(models.Book)

    # Try direct title/description search
    search_results = books_query.filter(
        models.Book.title.ilike(f"%{q}%") |
        (models.Book.description != None & models.Book.description.ilike(f"%{q}%"))
    ).all()

    # If no direct matches, try category-based search
    if not search_results and search_terms:
        from sqlalchemy import or_
        search_conditions = []
        for term in search_terms[:3]:  # Limit to top 3 terms
            search_conditions.append(
                or_(
                    models.Book.title.ilike(f"%{term}%"),
                    models.Book.description.ilike(f"%{term}%")
                )
            )

        if search_conditions:
            search_results = books_query.filter(or_(*search_conditions)).limit(5).all()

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
    return {
        "query": q,
        "response": f"""I searched our library catalogue for books related to "{q}" but found no matches.

Our AI has only access to the {db.query(models.Book).count()} sample records currently in the system. The catalogue covers:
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