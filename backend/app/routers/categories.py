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