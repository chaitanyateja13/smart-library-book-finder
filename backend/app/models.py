"""Database models for the Smart Library Book Finder."""

from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Float, ForeignKey, Table
from sqlalchemy.orm import relationship
from app.database import Base


# Association tables for many-to-many relationships
book_categories = Table(
    "book_categories",
    Base.metadata,
    Column("book_id", ForeignKey("books.id"), primary_key=True),
    Column("category_id", ForeignKey("categories.id"), primary_key=True),
)

book_authors = Table(
    "book_authors",
    Base.metadata,
    Column("book_id", ForeignKey("books.id"), primary_key=True),
    Column("author_id", ForeignKey("authors.id"), primary_key=True),
)


def utcnow():
    """Timezone-aware UTC datetime."""
    return datetime.now(timezone.utc)


class Book(Base):
    """Book model representing library books."""
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    isbn = Column(String, nullable=True, unique=True)
    publisher = Column(String, nullable=True)
    publication_year = Column(Integer, nullable=True)
    is_sample = Column(Boolean, default=True, nullable=False)
    availability = Column(String, default="Available", nullable=False)  # Available, Issued, Unavailable
    created_at = Column(DateTime, default=utcnow)
    updated_at = Column(DateTime, default=utcnow, onupdate=utcnow)

    # Foreign key relationships
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)

    # Relationships
    categories = relationship("Category", secondary=book_categories, back_populates="books")
    authors = relationship("Author", secondary=book_authors, back_populates="books")
    location = relationship("Location", back_populates="books")
    embedding = Column(String, nullable=True)  # Cached vector reference (disk-based in embeddings_cache/)


class Category(Base):
    """Category model for book classification."""
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(Text, nullable=True)

    books = relationship("Book", secondary=book_categories, back_populates="categories")


class Author(Base):
    """Author model for book authors."""
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    biography = Column(Text, nullable=True)
    birth_year = Column(Integer, nullable=True)
    death_year = Column(Integer, nullable=True)

    books = relationship("Book", secondary=book_authors, back_populates="authors")


class Location(Base):
    """Physical location model for books in the library."""
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    building = Column(String, nullable=False)
    floor = Column(String, nullable=False)
    section = Column(String, nullable=False)
    rack = Column(String, nullable=True)
    shelf = Column(String, nullable=True)

    books = relationship("Book", back_populates="location")

    def __repr__(self):
        return f"Location({self.building}, {self.floor}, {self.section}, {self.rack}, {self.shelf})"


class Admin(Base):
    """Admin user model for authentication."""
    __tablename__ = "admin"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    created_at = Column(DateTime, default=utcnow)


class SearchLog(Base):
    """Search log model for analytics."""
    __tablename__ = "search_logs"

    id = Column(Integer, primary_key=True, index=True)
    query = Column(String, nullable=False)
    result_count = Column(Integer, nullable=True)
    timestamp = Column(DateTime, default=utcnow)
    ip_address = Column(String, nullable=True)