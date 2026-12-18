#!/usr/bin/env python3
"""Database seeder script for populating sample library data."""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import engine, SessionLocal, Base
from app import models
from app.seed_data import generate_books, CATEGORIES, AUTHORS
from datetime import datetime


def create_tables():
    """Create database tables."""
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully.")


def seed_database(book_count: int = 500):
    """Seed the database with sample book records."""
    db = SessionLocal()

    try:
        # Clear existing data
        db.query(models.Book).delete()
        db.query(models.Category).delete()
        db.query(models.Author).delete()
        db.query(models.Location).delete()
        db.commit()

        # Generate and insert books
        books_data = generate_books(book_count)

        for book_data in books_data:
            # Create or get authors
            authors = []
            for author_name in book_data["authors"]:
                author = db.query(models.Author).filter(models.Author.name == author_name).first()
                if not author:
                    author = models.Author(name=author_name)
                    db.add(author)
                    db.flush()
                authors.append(author)

            # Create or get categories
            categories = []
            for cat_name in book_data["categories"]:
                category = db.query(models.Category).filter(models.Category.name == cat_name).first()
                if not category:
                    category = models.Category(name=cat_name)
                    db.add(category)
                    db.flush()
                categories.append(category)

            # Create or get location
            location = None
            if book_data.get("location_building"):
                location = db.query(models.Location).filter(
                    models.Location.building == book_data["location_building"],
                    models.Location.floor == book_data["location_floor"],
                    models.Location.section == book_data["location_section"],
                    models.Location.rack == book_data.get("location_rack"),
                    models.Location.shelf == book_data.get("location_shelf")
                ).first()

                if not location:
                    location = models.Location(
                        building=book_data["location_building"],
                        floor=book_data["location_floor"],
                        section=book_data["location_section"],
                        rack=book_data.get("location_rack"),
                        shelf=book_data.get("location_shelf")
                    )
                    db.add(location)
                    db.flush()

            # Create book
            book = models.Book(
                title=book_data["title"],
                description=book_data["description"],
                isbn=book_data.get("isbn"),
                publisher=book_data["publisher"],
                publication_year=book_data["publication_year"],
                is_sample=book_data["is_sample"],
                availability=book_data["availability"],
                authors=authors,
                categories=categories,
                location=location
            )
            db.add(book)

        db.commit()

        # Count results
        book_count = db.query(models.Book).count()
        category_count = db.query(models.Category).count()
        author_count = db.query(models.Author).count()
        location_count = db.query(models.Location).count()

        print(f"Database seeded successfully!")
        print(f"  Books: {book_count}")
        print(f"  Categories: {category_count}")
        print(f"  Authors: {author_count}")
        print(f"  Locations: {location_count}")

    finally:
        db.close()


if __name__ == "__main__":
    # Create tables first
    create_tables()

    # Seed with 500 books
    seed_database(500)