"""Pytest configuration and fixtures."""

import pytest
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import Base, engine, SessionLocal
from app import models
from app.main import app
from fastapi.testclient import TestClient


@pytest.fixture
def db():
    """Create a test database session."""
    # Create tables
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    # Override settings for testing
    os.environ['DATABASE_URL'] = 'sqlite:///./test.db'

    # Recreate tables
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    # Create test admin user
    from app.routers.admin import get_password_hash
    db = SessionLocal()
    admin = models.Admin(username='testadmin', hashed_password=get_password_hash('testpass123'))
    db.add(admin)
    db.commit()
    db.close()

    with TestClient(app) as c:
        yield c

    # Cleanup
    if os.path.exists('./test.db'):
        os.remove('./test.db')