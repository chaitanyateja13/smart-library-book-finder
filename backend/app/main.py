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
from app.search_engine import EmbeddingService

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize services
db = SessionLocal()
try:
    # Initialize admin user on startup
    admin.init_admin(db)

    # Seed the database automatically if it is empty (e.g. first deploy)
    if db.query(models.Book).count() == 0:
        from app.seed import seed_database
        seed_database(500)
        print("Database was empty — seeded 500 sample books.")

    # Pre-generate embeddings
    emb_service = EmbeddingService(db)
    emb_service.ensure_embeddings_generated()
    print(f"Initialized embeddings for {len(emb_service.embeddings)} books")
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