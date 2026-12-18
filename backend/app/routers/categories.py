"""Categories router for book category management."""

from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models

router = APIRouter(prefix="/api/categories", tags=["categories"])


@router.get("/", response_model=List[dict])
async def list_categories(db: Session = Depends(get_db)):
    """List all book categories."""
    categories = db.query(models.Category).all()
    return [
        {
            "id": cat.id,
            "name": cat.name,
            "description": cat.description,
            "book_count": len(cat.books)
        }
        for cat in categories
    ]


@router.get("/stats", response_model=dict)
async def get_category_stats(db: Session = Depends(get_db)):
    """Get category statistics for analytics."""
    total_categories = db.query(models.Category).count()
    total_books = db.query(models.Book).count()
    available_books = db.query(models.Book).filter(models.Book.availability == 'Available').count()
    unavailable_books = db.query(models.Book).filter(models.Book.availability != 'Available').count()

    # Get top categories by book count
    category_counts = db.query(
        models.Category.name,
        models.Category.id,
    ).join(
        models.book_categories,
        models.Category.id == models.book_categories.c.category_id
    ).group_by(
        models.Category.id, models.Category.name
    ).order_by(
        models.book_categories.c.book_id.desc()
    ).limit(10).all()

    return {
        "total_categories": total_categories,
        "total_books": total_books,
        "available_books": available_books,
        "unavailable_books": unavailable_books,
        "categories": [{"name": c[0], "id": c[1]} for c in category_counts]
    }


@router.get("/{category_name}/books", response_model=List[dict])
async def get_category_books(
    category_name: str,
    db: Session = Depends(get_db)
):
    """Get all books in a specific category."""
    category = db.query(models.Category).filter(models.Category.name == category_name).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    books = category.books
    return [
        {
            "id": book.id,
            "title": book.title,
            "authors": [a.name for a in book.authors],
            "availability": book.availability,
            "is_sample": book.is_sample
        }
        for book in books
    ]