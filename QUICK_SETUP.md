# Quick Setup Guide

## Step 1: Install PostgreSQL

### macOS (using Homebrew):
```bash
# Install Homebrew if you don't have it
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install PostgreSQL
brew install postgresql@14

# Start PostgreSQL service
brew services start postgresql@14

# Add to PATH (add to ~/.zshrc or ~/.bash_profile)
echo 'export PATH="/opt/homebrew/opt/postgresql@14/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

### macOS (using Postgres.app):
1. Download from: https://postgresapp.com/
2. Install and launch Postgres.app
3. Click "Initialize" to create a new server

### Alternative: Use SQLite for Development

If you want to get started quickly without PostgreSQL, you can modify the backend to use SQLite:

1. Edit `backend/config.py`:
```python
SQLALCHEMY_DATABASE_URI = 'sqlite:///brightsteps.db'
```

2. Skip database creation step and proceed to backend setup.

## Step 2: Create Database

Once PostgreSQL is installed:

```bash
# Create database
createdb brightsteps

# Or using psql:
psql postgres
CREATE DATABASE brightsteps;
\q
```

## Step 3: Setup Backend

```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp env.example .env

# Edit .env with your database URL:
# DATABASE_URL=postgresql://your_username@localhost:5432/brightsteps
# Or for SQLite: DATABASE_URL=sqlite:///brightsteps.db

# Initialize database (creates tables)
python app.py
# Press Ctrl+C after you see "Running on http://127.0.0.1:5000"

# Seed sample data
python seed_db.py
```

## Step 4: Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Create .env file (optional, defaults work)
cp env.example .env
```

## Step 5: Start Servers

### Option A: Use the startup script
```bash
# Make script executable (if not already)
chmod +x start.sh

# Run the script
./start.sh
```

### Option B: Manual start (two terminals)

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

## Step 6: Access Application

Open your browser and go to: **http://localhost:3000**

### Login Credentials:
- **Teacher**: `teacher1` / `password123`
- **Student**: `student1` / `password123`
- **Parent**: `parent1` / `password123`

## Troubleshooting

### PostgreSQL Issues:

**If `createdb` command not found:**
- Ensure PostgreSQL is installed and in PATH
- Try: `psql -U postgres -c "CREATE DATABASE brightsteps;"`
- Or use pgAdmin GUI tool

**If connection refused:**
- Ensure PostgreSQL is running: `brew services list` (macOS)
- Check if service is running: `pg_isready`

**If authentication fails:**
- Check your username in `.env`: `postgresql://YOUR_USERNAME@localhost:5432/brightsteps`
- Default macOS user is usually your system username

### Python Issues:

**If `python3` not found:**
- Install Python 3.8+: `brew install python3`
- Or use `python` instead of `python3`

**If virtual environment fails:**
- Ensure you have Python 3.8+
- Try: `python -m venv venv` instead

### Node.js Issues:

**If `npm` not found:**
- Install Node.js: `brew install node`
- Or download from: https://nodejs.org/

**If port 3000 or 5000 in use:**
- Kill existing process:
  ```bash
  lsof -ti:5000 | xargs kill  # Backend
  lsof -ti:3000 | xargs kill  # Frontend
  ```

## Quick SQLite Alternative

If you want to skip PostgreSQL setup entirely for quick testing:

1. **Modify `backend/config.py`:**
```python
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///brightsteps.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'your-secret-key-change-in-production')
    JWT_ACCESS_TOKEN_EXPIRES = False
```

2. **Skip database creation step**
3. **Proceed with backend setup**
4. **Note**: SQLite has limitations but works for development/testing

## Next Steps

Once everything is running:
1. Login as a teacher and create quizzes
2. Login as a student and take quizzes
3. View dashboards and analytics
4. Generate learning paths
5. Explore student clustering (teacher view)


