"""Tests for admin authentication and operations."""

import pytest
from app import models
from app.database import Base, engine, SessionLocal, get_db
from app.routers.admin import get_password_hash, verify_password, create_access_token
from fastapi.testclient import TestClient
from app.main import app


def setup_module():
    """Set up test database."""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


class TestAdminAuth:
    """Tests for admin authentication."""

    def setup_method(self):
        """Set up test database for each test."""
        db = SessionLocal()
        db.query(models.Admin).delete()
        db.commit()
        db.close()

    def test_password_hashing(self):
        """Test password hashing and verification."""
        password = 'testpassword123'
        hashed = get_password_hash(password)

        assert hashed != password
        assert verify_password(password, hashed) is True
        assert verify_password('wrongpassword', hashed) is False

    def test_admin_login(self, client):
        """Test admin login endpoint."""
        # Create admin user
        db = SessionLocal()
        admin = models.Admin(
            username='testadmin',
            hashed_password=get_password_hash('correctpassword')
        )
        db.add(admin)
        db.commit()
        db.close()

        # Test correct login
        response = client.post('/api/admin/login', data={
            'username': 'testadmin',
            'password': 'correctpassword'
        })
        assert response.status_code == 200
        data = response.json()
        assert 'access_token' in data
        assert data['token_type'] == 'bearer'

    def test_admin_login_wrong_password(self, client):
        """Test admin login with wrong password."""
        db = SessionLocal()
        admin = models.Admin(
            username='testadmin',
            hashed_password=get_password_hash('correctpassword')
        )
        db.add(admin)
        db.commit()
        db.close()

        response = client.post('/api/admin/login', data={
            'username': 'testadmin',
            'password': 'wrongpassword'
        })
        assert response.status_code == 400

    def test_jwt_token_validation(self):
        """Test JWT token encoding and decoding."""
        token = create_access_token({'sub': 1})
        assert token is not None

        from jose import jwt
        import os
        SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-this')
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        assert payload['sub'] == 1


class TestAdminRoutes:
    """Tests for admin routes."""

    def setup_method(self):
        """Set up test database for each test."""
        db = SessionLocal()
        db.query(models.Book).delete()
        db.query(models.Admin).delete()
        db.commit()
        db.close()

    def test_admin_me_endpoint(self, client):
        """Test getting current admin info."""
        # Create admin
        db = SessionLocal()
        admin = models.Admin(
            username='testadmin',
            hashed_password=get_password_hash('password')
        )
        db.add(admin)
        db.commit()
        db.close()

        # Get token
        response = client.post('/api/admin/login', data={
            'username': 'testadmin',
            'password': 'password'
        })
        token = response.json()['access_token']

        # Test protected endpoint
        response = client.get('/api/admin/me', cookies={'access_token': token})
        assert response.status_code == 200
        data = response.json()
        assert data['username'] == 'testadmin'

    def test_unauthenticated_admin_access(self, client):
        """Test that unauthenticated requests to admin endpoints are rejected."""
        response = client.get('/api/admin/me')
        assert response.status_code == 401