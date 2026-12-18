"""Admin router for authentication and management operations."""

import os
from datetime import datetime, timedelta
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, status, Cookie
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import JWTError, jwt
from pydantic import BaseModel, ConfigDict

from app.database import get_db
from app import models

router = APIRouter(prefix="/api/admin", tags=["admin"])

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT settings
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-this")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours

oauth2_scheme = OAuth2PasswordTokenUrl("/api/admin/login")


def verify_password(plain_password: str, hashed_password: str):
    """Verify a password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str):
    """Hash a password."""
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create a JWT access token."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


async def get_current_admin(
    db: Session = Depends(get_db),
    token: Optional[str] = Cookie(None)
):
    """Get current admin from JWT token."""
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        admin_id: int = payload.get("sub")
        if admin_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

    admin = db.query(models.Admin).filter(models.Admin.id == admin_id).first()
    if admin is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Admin not found")

    return admin


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    username: Optional[str] = None


class AdminLogin(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    username: str
    password: str


class AdminResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
    created_at: Optional[datetime] = None


# Initialize admin user
def init_admin(db: Session):
    """Create default admin user if not exists."""
    admin_username = os.getenv("ADMIN_USERNAME", "admin")
    admin_password = os.getenv("ADMIN_PASSWORD", "changeme123")

    if not db.query(models.Admin).filter(models.Admin.username == admin_username).first():
        hashed_password = get_password_hash(admin_password)
        admin = models.Admin(username=admin_username, hashed_password=hashed_password)
        db.add(admin)
        db.commit()


@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """Authenticate admin and return JWT token."""
    user = db.query(models.Admin).filter(models.Admin.username == form_data.username).first()

    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"sub": user.id}, expires_delta=access_token_expires)

    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/logout")
async def logout(response: dict, token: Optional[str] = Cookie(None)):
    """Logout admin by clearing token cookie."""
    return {"message": "Logged out successfully"}


@router.get("/me", response_model=AdminResponse)
async def read_admin(current_admin: models.Admin = Depends(get_current_admin)):
    """Get current admin info."""
    return current_admin


@router.post("/create-admin", status_code=201)
async def create_admin(
    admin_data: AdminLogin,
    db: Session = Depends(get_db),
    current_admin: models.Admin = Depends(get_current_admin)
):
    """Create a new admin user (existing admin only)."""
    existing = db.query(models.Admin).filter(models.Admin.username == admin_data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Admin already exists")

    hashed_password = get_password_hash(admin_data.password)
    admin = models.Admin(username=admin_data.username, hashed_password=hashed_password)
    db.add(admin)
    db.commit()
    db.refresh(admin)

    return {"id": admin.id, "username": admin.username, "created_at": admin.created_at}