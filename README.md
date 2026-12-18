# Smart Library Book Finder AI

An AI-powered library book discovery system that helps users find books using natural language search.

## Overview

Smart Library Book Finder AI is a web-based application designed to make finding books in a library quick and intuitive. Instead of searching through physical catalogs or asking librarians, users can simply describe what they want to learn and get relevant book recommendations with exact physical locations.

### Key Features

- **AI-Powered Semantic Search**: Understands natural language queries and finds books based on meaning, not just keywords
- **Book Recommendations**: Suggests relevant books based on user interests and search patterns
- **Physical Book Location**: Shows exact building, floor, section, rack, and shelf for each book
- **AI Library Assistant**: Conversation-based book discovery tool
- **Admin Dashboard**: Secure management interface for adding, editing, and deleting books
- **Sample Dataset**: ~500 fictional sample books clearly labeled and flagged

## Tech Stack

### Frontend
- **React 18** with TypeScript
- **Vite** for fast development
- **Tailwind CSS** for styling
- **Lucide React** for icons
- **React Router** for page navigation
- **Axios** for API communication

### Backend
- **FastAPI** for REST APIs
- **SQLAlchemy** for database ORM
- **Sentence Transformers** (all-MiniLM-L6-v2) for semantic search
- **SQLite** (development) / PostgreSQL (production)
- **bcrypt** for password hashing
- **PyJWT** for authentication

## Project Structure

```
smart-library-book-finder/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI entry point
│   │   ├── database.py      # Database configuration
│   │   ├── models.py        # SQLAlchemy models
│   │   ├── abi.py           # Semantic search service
│   │   └── routers/         # API route handlers
│   │       ├── books.py
│   │       ├── categories.py
│   │       ├── admin.py
│   │       └── assistant.py
│   ├── app/seed.py          # Database seeder
│   ├── app/seed_data.py     # Sample book data generator
│   ├── requirements.txt
│   └── README.md
├── frontend/
│   ├── src/
│   │   ├── pages/           # React pages
│   │   ├── components/      # Reusable components
│   │   └── lib/             # Utilities and types
│   ├── public/              # Static assets
│   ├── vite.config.ts
│   └── package.json
└── docs/
    └── PROJECT_SPEC.md      # Full project specification
```

## Setup Instructions (Windows PowerShell)

### Prerequisites
- Python 3.10+ installed
- Node.js 18+ installed
- Git installed

### 1. Clone the Repository
```powershell
cd C:\Users\chait\OneDrive\Desktop\smart-library-book-finder
```

### 2. Setup Backend

```powershell
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Set up environment variables
Copy-Item .env.example .env
# Edit .env with your admin credentials
notepad .env

# Create database and seed with sample data
python -m app.seed
```

### 3. Setup Frontend

```powershell
# Open new PowerShell window
cd frontend

# Install dependencies
npm install

# Copy environment
Copy-Item .env.example .env
```

### 4. Run the Applications

```powershell
# Terminal 1: Start Backend (from backend directory)
.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --port 8000

# Terminal 2: Start Frontend (from frontend directory)
npm run dev
```

The application will be available at:
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000

## Create Admin Account

After seeding the database, an admin account is automatically created with credentials from `.env`:

```
ADMIN_USERNAME=admin
ADMIN_PASSWORD=changeme123
```

**Important**: Change the password after first login!

## Database Seeding

The database comes pre-seeded with 500 fictional sample books:

```powershell
# Re-seed (clears existing data)
python -m app.seed
```

All sample books have `is_sample = true` and are clearly marked in the UI.

## Running Tests

```powershell
# From backend directory
.\venv\Scripts\Activate.ps1
pytest tests/ -v
```

## Deployment Notes

### Frontend Deployment (Vercel)
1. Push to GitHub repository
2. Connect Vercel to your GitHub repo
3. Set environment variable: `VITE_API_URL` to your backend URL
4. Deploy

### Backend Deployment (Render)
1. Create Render PostgreSQL database
2. Set `DATABASE_URL` environment variable
3. Set `ADMIN_USERNAME` and `ADMIN_PASSWORD`
4. Deploy from GitHub

### Environment Variables Required for Production
- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: Strong random secret
- `ADMIN_USERNAME`: Admin username
- `ADMIN_PASSWORD`: Strong admin password
- `ALLOWED_ORIGINS`: Comma-separated list of frontend URLs

## Manual Test Checklist

### Public Pages
- [ ] Home page displays hero search and categories
- [ ] Search returns relevant results
- [ ] Book details page shows all information
- [ ] Physical location displayed correctly
- [ ] Category browsing works
- [ ] AI Assistant responds to queries
- [ ] Sample record badge visible on all pages

### Admin Pages
- [ ] Admin login works
- [ ] Dashboard shows statistics
- [ ] Can add new book
- [ ] Can edit existing book
- [ ] Can delete book (with confirmation)
- [ ] Availability can be updated
- [ ] JWT authentication works
- [ ] Unauthenticated admin access blocked

### Technical
- [ ] CORS configured correctly
- [ ] No secrets in repository
- [ ] All API endpoints respond
- [ ] Search handles Unicode properly
- [ ] Error pages display correctly

## Security Notes

- Single admin account only
- Passwords hashed with bcrypt
- JWT tokens for session management
- No public registration
- Input validation on all fields
- CORS restrictions configurable

## License

MIT License

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a pull request

---

## GitHub Push Instructions

When ready to publish:

```powershell
# Add all files (excluding .env and database)
git add .

# Commit
git commit -m "Complete Smart Library Book Finder implementation"

# Create repository on GitHub (via GitHub website)

# Add remote (replace YOUR-USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR-USERNAME/smart-library-book-finder.git

# Push
git push -u origin main
```

## Notes
- All books are clearly labeled as "Sample record" 
- ISBNs are fictional and marked as sample data
- No real-world bibliographic information is presented as verified
- The AI Assistant only uses actual catalogue data