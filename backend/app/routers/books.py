"""Books router for CRUD operations and search."""

from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from pydantic import BaseModel, ConfigDict, field_serializer

from app.database import get_db
from app import models

router = APIRouter(prefix="/api/books", tags=["books"])


class BookBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    title: str
    description: Optional[str] = None
    isbn: Optional[str] = None
    publisher: Optional[str] = None
    publication_year: Optional[int] = None
    is_sample: bool = True
    availability: str = "Available"


class BookCreate(BookBase):
    categories: List[str] = []
    authors: List[str] = []
    location_building: Optional[str] = None
    location_floor: Optional[str] = None
    location_section: Optional[str] = None
    location_rack: Optional[str] = None
    location_shelf: Optional[str] = None


class BookUpdate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    title: Optional[str] = None
    description: Optional[str] = None
    isbn: Optional[str] = None
    publisher: Optional[str] = None
    publication_year: Optional[int] = None
    is_sample: Optional[bool] = None
    availability: Optional[str] = None
    categories: Optional[List[str]] = None
    authors: Optional[List[str]] = None
    location_building: Optional[str] = None
    location_floor: Optional[str] = None
    location_section: Optional[str] = None
    location_rack: Optional[str] = None
    location_shelf: Optional[str] = None


class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str] = None
    isbn: Optional[str] = None
    publisher: Optional[str] = None
    publication_year: Optional[int] = None
    is_sample: bool
    availability: str
    categories: List[str] = []
    authors: List[str] = []
    location: Optional[dict] = None


class BookDetailResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str] = None
    isbn: Optional[str] = None
    publisher: Optional[str] = None
    publication_year: Optional[int] = None
    is_sample: bool
    availability: str
    categories: List[str] = []
    authors: List[str] = []
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    location: Optional[dict] = None

    @field_serializer('created_at', 'updated_at', when_used='json')
    def serialize_datetime(self, value):
        if value is None:
            return None
        return value.isoformat() if hasattr(value, 'isoformat') else str(value)


def get_or_create_category(db: Session, name: str):
    """Get or create a category by name."""
    category = db.query(models.Category).filter(models.Category.name == name).first()
    if not category:
        category = models.Category(name=name)
        db.add(category)
        db.commit()
        db.refresh(category)
    return category


def get_or_create_author(db: Session, name: str):
    """Get or create an author by name."""
    author = db.query(models.Author).filter(models.Author.name == name).first()
    if not author:
        author = models.Author(name=name)
        db.add(author)
        db.commit()
        db.refresh(author)
    return author


def get_or_create_location(db: Session, building: str, floor: str, section: str,
                           rack: Optional[str] = None, shelf: Optional[str] = None):
    """Get or create a location."""
    location = db.query(models.Location).filter(
        models.Location.building == building,
        models.Location.floor == floor,
        models.Location.section == section,
        models.Location.rack == rack,
        models.Location.shelf == shelf
    ).first()
    if not location:
        location = models.Location(
            building=building,
            floor=floor,
            section=section,
            rack=rack,
            shelf=shelf
        )
        db.add(location)
        db.commit()
        db.refresh(location)
    return location


def serialize_book(book: models.Book) -> dict:
    """Serialize a book model to a dict suitable for response models."""
    return {
        'id': book.id,
        'title': book.title,
        'description': book.description,
        'isbn': book.isbn,
        'publisher': book.publisher,
        'publication_year': book.publication_year,
        'is_sample': book.is_sample,
        'availability': book.availability,
        'categories': [c.name for c in (book.categories or [])],
        'authors': [a.name for a in (book.authors or [])],
        'location': {
            'building': book.location.building,
            'floor': book.location.floor,
            'section': book.location.section,
            'rack': book.location.rack,
            'shelf': book.location.shelf
        } if book.location else None,
        'created_at': book.created_at,
        'updated_at': book.updated_at
    }


@router.get("/", response_model=List[BookResponse])
async def list_books(
    db: Session = Depends(get_db),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, le=100),
    availability: Optional[str] = None,
    category: Optional[str] = None,
):
    """List books with pagination and optional filters."""
    query = db.query(models.Book)

    if availability:
        query = query.filter(models.Book.availability == availability)

    if category:
        query = query.join(models.Book.categories).filter(models.Category.name == category)

    books = query.offset(skip).limit(limit).all()
    return [serialize_book(b) for b in books]


@router.get("/search", response_model=List[BookResponse])
async def search_books(
    db: Session = Depends(get_db),
    q: str = Query(..., min_length=1),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, le=100),
    availability: Optional[str] = None,
):
    """Search books by title or description."""
    search_pattern = f"%{q}%"
    query = db.query(models.Book).filter(
        (func.lower(models.Book.title).like(func.lower(search_pattern))) |
        (models.Book.description != None and func.lower(models.Book.description).like(func.lower(search_pattern)))
    )

    if availability:
        query = query.filter(models.Book.availability == availability)

    books = query.offset(skip).limit(limit).all()
    return [serialize_book(b) for b in books]


@router.get("/{book_id}", response_model=BookDetailResponse)
async def get_book(book_id: int, db: Session = Depends(get_db)):
    """Get a specific book by ID."""
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return serialize_book(book)


@router.post("/", response_model=BookResponse, status_code=201)
async def create_book(book: BookCreate, db: Session = Depends(get_db)):
    """Create a new book (admin only - requires auth in production)."""
    db_book = models.Book(
        title=book.title,
        description=book.description,
        isbn=book.isbn,
        publisher=book.publisher,
        publication_year=book.publication_year,
        is_sample=book.is_sample,
        availability=book.availability,
    )

    db.add(db_book)
    db.commit()
    db.refresh(db_book)

    # Handle categories
    for cat_name in book.categories:
        category = get_or_create_category(db, cat_name)
        db_book.categories.append(category)

    # Handle authors
    for author_name in book.authors:
        author = get_or_create_author(db, author_name)
        db_book.authors.append(author)

    # Handle location
    if book.location_building:
        location = get_or_create_location(
            db, book.location_building, book.location_floor,
            book.location_section, book.location_rack, book.location_shelf
        )
        db_book.location = location

    db.commit()
    db.refresh(db_book)

    return serialize_book(db_book)


@router.put("/{book_id}", response_model=BookDetailResponse)
async def update_book(book_id: int, book_update: BookUpdate, db: Session = Depends(get_db)):
    """Update a book (admin only - requires auth in production)."""
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")

    update_data = book_update.model_dump(exclude_unset=True)

    # Handle simple fields
    simple_fields = ['title', 'description', 'isbn', 'publisher', 'publication_year',
                     'is_sample', 'availability']
    for field in simple_fields:
        if field in update_data and update_data[field] is not None:
            setattr(db_book, field, update_data[field])

    # Handle categories
    if 'categories' in update_data and update_data['categories'] is not None:
        db_book.categories = []
        for cat_name in update_data['categories']:
            category = get_or_create_category(db, cat_name)
            db_book.categories.append(category)

    # Handle authors
    if 'authors' in update_data and update_data['authors'] is not None:
        db_book.authors = []
        for author_name in update_data['authors']:
            author = get_or_create_author(db, author_name)
            db_book.authors.append(author)

    # Handle location
    if 'location_building' in update_data:
        if update_data['location_building']:
            location = get_or_create_location(
                db,
                update_data.get('location_building'),
                update_data.get('location_floor', ''),
                update_data.get('location_section', ''),
                update_data.get('location_rack'),
                update_data.get('location_shelf')
            )
            db_book.location = location
        else:
            db_book.location = None

    db.commit()
    db.refresh(db_book)

    return serialize_book(db_book)


@router.delete("/{book_id}", status_code=204)
async def delete_book(book_id: int, db: Session = Depends(get_db)):
    """Delete a book (admin only - requires auth in production)."""
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")

    db.delete(db_book)
    db.commit()

    return None