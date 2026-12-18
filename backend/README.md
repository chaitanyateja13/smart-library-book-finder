# Smart Library Book Finder - Backend

API for the AI-powered library book discovery system.

## Setup (Windows PowerShell)

```powershell
# Navigate to backend directory
cd smart-library-book-finder/backend

# Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Copy .env.example to .env and configure
Copy-Item .env.example .env
# Edit .env with your admin credentials
```

## Initialize Database with Sample Data

```powershell
# Create tables and seed with 500 sample books
python -m app.seed
```

## Run the Server

```powershell
# Start FastAPI server
uvicorn app.main:app --reload --port 8000
```

API will be available at http://localhost:8000

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `GET /api/books` - List books (paginated)
- `GET /api/books/{id}` - Get book details
- `GET /api/books/search` - Search books
- `POST /api/books` - Create book (requires admin auth)
- `PUT /api/books/{id}` - Update book (requires admin auth)
- `DELETE /api/books/{id}` - Delete book (requires admin auth)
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
# Run pytest tests
pytest tests/
```