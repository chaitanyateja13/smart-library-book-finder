"""Admin router: single-admin authentication and session handling."""

import os
from datetime import datetime, timedelta, timezone
from typing import Optional

import bcrypt
from dotenv import load_dotenv
from fastapi import APIRouter, Cookie, Depends, HTTPException, Response, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from app import models
from app.database import get_db

load_dotenv()

router = APIRouter(prefix="/api/admin", tags=["admin"])

# ---------------------------------------------------------------------------
# Settings (all secrets come from environment variables / backend/.env)
# ---------------------------------------------------------------------------
SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError(
        "SECRET_KEY is not set. Copy .env.example to .env and set SECRET_KEY "
        "to a long random string."
    )

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours

COOKIE_NAME = "admin_token"
COOKIE_SECURE = os.getenv("COOKIE_SECURE", "false").lower() == "true"
# Use COOKIE_SAMESITE=none (with COOKIE_SECURE=true) if frontend and backend
# are deployed on different domains, e.g. Vercel + Render.
COOKIE_SAMESITE = os.getenv("COOKIE_SAMESITE", "lax").lower()

# Reads an "Authorization: Bearer <token>" header if one is sent.
# auto_error=False so the httpOnly cookie can be used instead.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/admin/login", auto_error=False)


# ---------------------------------------------------------------------------
# Password hashing (bcrypt used directly; avoids passlib/bcrypt version clashes)
# ---------------------------------------------------------------------------
def _to_bytes(password: str) -> bytes:
    # bcrypt only uses the first 72 bytes
    return password.encode("utf-8")[:72]


def get_password_hash(password: str) -> str:
    """Hash a password with bcrypt."""
    return bcrypt.hashpw(_to_bytes(password), bcrypt.gensalt()).decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Check a password against its bcrypt hash."""
    try:
        return bcrypt.checkpw(_to_bytes(plain_password), hashed_password.encode("utf-8"))
    except ValueError:
        return False


# ---------------------------------------------------------------------------
# JWT helpers
# ---------------------------------------------------------------------------
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create a signed JWT."""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


async def get_current_admin(
    db: Session = Depends(get_db),
    bearer_token: Optional[str] = Depends(oauth2_scheme),
    cookie_token: Optional[str] = Cookie(default=None, alias=COOKIE_NAME),
) -> models.Admin:
    """Return the logged-in admin, or raise 401. Used by every admin-only route."""
    token = cookie_token or bearer_token
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated"
        )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        admin_id = int(payload.get("sub"))
    except (JWTError, TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
        )

    admin = db.query(models.Admin).filter(models.Admin.id == admin_id).first()
    if admin is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Admin not found"
        )
    return admin


# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class AdminResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
    created_at: Optional[datetime] = None


# ---------------------------------------------------------------------------
# Single-admin bootstrap
# ---------------------------------------------------------------------------
def init_admin(db: Session) -> None:
    """Make sure exactly one admin exists, using ADMIN_USERNAME / ADMIN_PASSWORD
    from the environment. Call this once on app startup and in the seed script."""
    username = os.getenv("ADMIN_USERNAME")
    password = os.getenv("ADMIN_PASSWORD")
    if not username or not password:
        raise RuntimeError(
            "ADMIN_USERNAME and ADMIN_PASSWORD must be set in backend/.env"
        )

    admin = db.query(models.Admin).first()
    if admin is None:
        db.add(models.Admin(username=username, hashed_password=get_password_hash(password)))
        db.commit()
        return

    # Keep the single admin in sync with .env
    changed = False
    if admin.username != username:
        admin.username = username
        changed = True
    if not verify_password(password, admin.hashed_password):
        admin.hashed_password = get_password_hash(password)
        changed = True
    if changed:
        db.commit()


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@router.post("/login", response_model=Token)
async def login(
    response: Response,
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """Check credentials, set an httpOnly cookie, and also return the token."""
    user = (
        db.query(models.Admin)
        .filter(models.Admin.username == form_data.username)
        .first()
    )
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )

    expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"sub": str(user.id)}, expires_delta=expires)

    response.set_cookie(
        key=COOKIE_NAME,
        value=access_token,
        max_age=ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        httponly=True,
        secure=COOKIE_SECURE,
        samesite=COOKIE_SAMESITE,
        path="/",
    )
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/logout")
async def logout(response: Response):
    """Log out by clearing the cookie."""
    response.delete_cookie(
        key=COOKIE_NAME,
        path="/",
        secure=COOKIE_SECURE,
        httponly=True,
        samesite=COOKIE_SAMESITE,
    )
    return {"message": "Logged out successfully"}


@router.get("/me", response_model=AdminResponse)
async def read_admin(current_admin: models.Admin = Depends(get_current_admin)):
    """Return the logged-in admin (used by the frontend to check the session)."""
    return current_admin