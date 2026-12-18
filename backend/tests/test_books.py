"""Tests for book CRUD operations."""

import pytest
from app import models
from app.database import Base, engine, SessionLocal, get_db
from app.main import app


class TestBookListing:
    """Tests for book listing and search."""

    def setup_method(self):
        """Set up fresh database for each test."""
        db = SessionLocal()
        db.query(models.Book).delete()
        db.query(models.Category).delete()
        db.query(models.Author).delete()
        db.query(models.Location).delete()
        db.commit()
        db.close()

    def test_list_books(self, client):
        """Test getting list of books."""
        # Create sample book
        db = SessionLocal()
        cat = models.Category(name='Programming')
        db.add(cat)
        db.commit()

        book = models.Book(
            title='Test Book',
            description='A test book',
            is_sample=True,
            availability='Available'
        )
        book.categories.append(cat)
        db.add(book)
        db.commit()
        db.close()

        response = client.get('/api/books')
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 1

    def test_search_books(self, client):
        """Test book search functionality."""
        db = SessionLocal()
        cat = models.Category(name='Programming')
        db.add(cat)

        book = models.Book(
            title='Python Programming Guide',
            description='Learn Python programming',
            is_sample=True,
            availability='Available'
        )
        book.categories.append(cat)
        db.add(book)
        db.commit()
        db.close()

        response = client.get('/api/books?availability=Available')
        assert response.status_code == 200

    def test_get_book_by_id(self, client):
        """Test getting a specific book by ID."""
        db = SessionLocal()
        cat = models.Category(name='Programming')
        db.add(cat)

        book = models.Book(
            title='Unique Test Book',
            description='Description',
            is_sample=True,
            availability='Available'
        )
        book.categories.append(cat)
        db.add(book)
        db.commit()
        book_id = book.id
        db.close()

        response = client.get(f'/api/books/{book_id}')
        assert response.status_code == 200
        data = response.json()
        assert data['title'] == 'Unique Test Book'

    def test_get_nonexistent_book(self, client):
        """Test getting a book that doesn't exist."""
        response = client.get('/api/books/99999')
        assert response.status_code == 404


class TestBookCRUD:
    """Tests for book creation, update, and deletion."""

    def setup_method(self):
        """Set up fresh database for each test."""
        db = SessionLocal()
        db.query(models.Book).delete()
        db.query(models.Category).delete()
        db.commit()
        db.close()

    def test_create_book(self, client):
        """Test creating a new book."""
        book_data = {
            'title': 'New Book Title',
            'description': 'New book description',
            'categories': ['Programming'],
            'authors': ['Test Author'],
            'location_building': 'Main Library',
            'location_floor': 'First Floor',
            'location_section': 'Computer Science',
            'availability': 'Available',
            'is_sample': True
        }

        response = client.post('/api/books', json=book_data)
        assert response.status_code == 201

    def test_update_book(self, client):
        """Test updating a book."""
        db = SessionLocal()
        cat = models.Category(name='Programming')
        db.add(cat)

        book = models.Book(
            title='Original Title',
            description='Original description',
            is_sample=True,
            availability='Available'
        )
        book.categories.append(cat)
        db.add(book)
        db.commit()
        book_id = book.id
        db.close()

        update_data = {
            'title': 'Updated Title',
            'description': 'Updated description'
        }
        response = client.put(f'/api/books/{book_id}', json=update_data)
        assert response.status_code == 200
        assert response.json()['title'] == 'Updated Title'

    def test_delete_book(self, client):
        """Test deleting a book."""
        db = SessionLocal()
        cat = models.Category(name='Programming')
        db.add(cat)

        book = models.Book(
            title='Book to Delete',
            description='Will be deleted',
            is_sample=True,
            availability='Available'
        )
        book.categories.append(cat)
        db.add(book)
        db.commit()
        book_id = book.id
        db.close()

        response = client.delete(f'/api/books/{book_id}')
        assert response.status_code == 204

        # Verify deletion
        db = SessionLocal()
        deleted = db.query(models.Book).filter(models.Book.id == book_id).first()
        assert deleted is None
        db.close()


class TestCategories:
    """Tests for category operations."""

    def setup_method(self):
        """Set up fresh database for each test."""
        db = SessionLocal()
        db.query(models.Book).delete()
        db.query(models.Category).delete()
        db.commit()
        db.close()

    def test_list_categories(self, client):
        """Test listing all categories."""
        db = SessionLocal()
        cat1 = models.Category(name='Programming')
        cat2 = models.Category(name='Mathematics')
        db.add(cat1)
        db.add(cat2)
        db.commit()
        db.close()

        response = client.get('/api/categories')
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 2

    def test_category_books(self, client):
        """Test getting books by category."""
        db = SessionLocal()
        cat = models.Category(name='Programming')
        db.add(cat)

        book = models.Book(
            title='Python Book',
            description='Learn Python',
            is_sample=True,
            availability='Available'
        )
        book.categories.append(cat)
        db.add(book)
        db.commit()
        db.close()

        response = client.get('/api/categories/Programming/books')
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 1