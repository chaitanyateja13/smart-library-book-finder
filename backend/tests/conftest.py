"""Pytest configuration and fixtures."""

import os
import sys
import pytest

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import Base, engine, SessionLocal, get_db
from app import models
from app.main import app
from fastapi.testclient import TestClient
from app.routers.admin import get_password_hash, init_admin


# Override settings for testing BEFORE importing app
os.environ['DATABASE_URL'] = 'sqlite:///./test.db'
os.environ['SECRET_KEY'] = 'test-secret-key-for-pytest'
os.environ['ADMIN_USERNAME'] = 'testadmin'
os.environ['ADMIN_PASSWORD'] = 'testpass123'


@pytest.fixture(scope="function")
def db():
    """Create a fresh test database session for each test."""
    # Drop and create all tables
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(scope="function")
def client(db):
    """Create a test client with a fresh database and admin user."""
    # Initialize admin user for this test
    admin = models.Admin(
        username=os.getenv('ADMIN_USERNAME'),
        hashed_password=get_password_hash(os.getenv('ADMIN_PASSWORD'))
    )
    db.add(admin)
    db.commit()

    # Override the get_db dependency
    def get_test_db():
        return db

    app.dependency_overrides[get_db] = get_test_db

    with TestClient(app) as c:
        yield c

    # Cleanup
    app.dependency_overrides.clear()


# Remove pytest.ini - use pyproject.toml for pytest-asyncio
pytest_plugins = ('pytest_asyncio',)