"""Main FastAPI application entry point."""

import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from app.routers import books, categories, admin, assistant
from app.database import engine, SessionLocal, Base
from app import models

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize admin user on startup
db = SessionLocal()
try:
    admin.init_admin(db)
finally:
    db.close()

app = FastAPI(
    title="Smart Library Book Finder API",
    description="AI-powered library book discovery system",
    version="0.1.0",
)

# Configure CORS
allowed_origins = os.getenv("ALLOWED_ORIGINS", "").split(",") if os.getenv("ALLOWED_ORIGINS") else []
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins if allowed_origins else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(books.router)
app.include_router(categories.router)
app.include_router(admin.router)
app.include_router(assistant.router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Smart Library Book Finder API", "version": "0.1.0"}


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}