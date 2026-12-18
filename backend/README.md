# Smart Library Book Finder - Backend

API for the AI-powered library book discovery system.

## Setup (Windows PowerShell)

```powershell
# Navigate to backend directory
cd smart-library-book-finder/backend

# Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies (may require internet)
pip install -r requirements.txt

# Set up environment variables
Copy-Item .env.example .env
# Edit .env with your admin credentials
notepad .env

# Create database and seed with sample data
python -m app.seed
```

## Run the Server

```powershell
uvicorn app.main:app --reload --port 8000
```

API will be available at http://localhost:8000

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `GET /api/books` - List books (paginated)
- `GET /api/books/{id}` - Get book details
- `GET /api/books/search` - Search books
- `POST /api/books` - Create book
- `PUT /api/books/{id}` - Update book
- `DELETE /api/books/{id}` - Delete book
- `GET /api/categories` - List categories
- `GET /api/categories/{name}/books` - Books by category
- `POST /api/admin/login` - Admin login (OAuth2 form)
- `GET /api/admin/me` - Get current admin info
- `GET /api/assistant/query` - AI assistant query

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | Database connection string | sqlite:///./library.db |
| ADMIN_USERNAME | Admin account username | admin |
| ADMIN_PASSWORD | Admin account password | changeme123 |
| SECRET_KEY | JWT secret key | your-secret-key |
| ALLOWED_ORIGINS | CORS origins (comma-separated) | * |

## Testing

```powershell
pip install pytest pytest-asyncio httpx
pytest tests/ -v
```

## Database Models

- **Book**: id, title, description, isbn, publisher, publication_year, is_sample, availability
- **Category**: id, name, description
- **Author**: id, name, biography
- **Location**: id, building, floor, section, rack, shelf
- **Admin**: id, username, hashed_password
- **SearchLog**: id, query, result_count, timestamp