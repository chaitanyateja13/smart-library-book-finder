"""Tests for admin authentication and operations."""

import pytest
from app import models
from app.database import Base, engine, SessionLocal, get_db
from app.routers.admin import get_password_hash, create_access_token
from fastapi.testclient import TestClient
from app.main import app


class TestAdminAuth:
    """Tests for admin authentication."""

    def setup_method(self):
        """Set up fresh database for each test."""
        db = SessionLocal()
        db.query(models.Book).delete()
        db.query(models.Category).delete()
        db.query(models.Admin).delete()
        db.commit()
        db.close()

    def test_password_hashing(self):
        """Test password hashing and verification."""
        password = 'testpassword123'
        hashed = get_password_hash(password)

        assert hashed != password
        assert hashed.startswith('$2b$')  # bcrypt hash
        assert get_password_hash('wrong') != hashed

    def test_admin_login(self, client):
        """Test admin login endpoint."""
        # Create admin user
        from app.routers.admin import verify_password
        db = SessionLocal()
        from app.routers.admin import get_password_hash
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
        }, allow_redirects=True)

        # Should get 401 for wrong password
        assert response.status_code == 401

    def test_jwt_token_validation(self):
        """Test JWT token encoding and decoding."""
        import os
        from jose import jwt

        from app.routers.admin import ALGORITHM, SECRET_KEY

        # Test with string subject as in the actual code
        token = create_access_token({'sub': '1'})
        assert token is not None

        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        assert payload['sub'] == '1'


class TestAdminRoutes:
    """Tests for admin routes."""

    def setup_method(self):
        """Set up fresh database for each test."""
        db = SessionLocal()
        db.query(models.Book).delete()
        db.query(models.Admin).delete()
        db.commit()
        db.close()

    def test_admin_me_endpoint(self, client):
        """Test getting current admin info."""
        # Login to get token
        response = client.post('/api/admin/login', data={
            'username': 'testadmin',
            'password': 'testpass123'
        })
        assert response.status_code == 200
        token = response.json()['access_token']

        # Test protected endpoint with cookie
        client.cookies.set('admin_token', token)
        response = client.get('/api/admin/me')
        assert response.status_code == 200
        data = response.json()
        assert data['username'] == 'testadmin'

    def test_unauthenticated_admin_access(self, client):
        """Test that unauthenticated requests to admin endpoints are rejected."""
        response = client.get('/api/admin/me')
        assert response.status_code == 401