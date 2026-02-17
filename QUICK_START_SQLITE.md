# Quick Start with SQLite

✅ **Configuration Updated!** The app is now configured to use SQLite by default, so you can run it immediately without PostgreSQL setup.

## What Changed

- ✅ Backend now defaults to SQLite (`sqlite:///brightsteps.db`)
- ✅ No database setup required - SQLite creates the database file automatically
- ✅ All features work the same as with PostgreSQL

## Run the App Now

### Option 1: Use the Startup Script (Easiest)

```bash
./start.sh
```

This will:
- Set up backend virtual environment (if needed)
- Install dependencies (if needed)
- Start backend on http://localhost:5000
- Start frontend on http://localhost:3000

### Option 2: Manual Setup

**Terminal 1 - Backend:**
```bash
cd backend

# Create virtual environment (first time only)
python3 -m venv venv
source venv/bin/activate

# Install dependencies (first time only)
pip install -r requirements.txt

# Create .env file (first time only)
cp env.example .env

# Start backend
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend

# Install dependencies (first time only)
npm install

# Start frontend
npm run dev
```

## First Time Setup Steps

1. **Backend Setup:**
   ```bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   cp env.example .env
   ```

2. **Initialize Database:**
   ```bash
   # Start backend once to create tables
   python app.py
   # Press Ctrl+C after you see it running
   
   # Seed sample data
   python seed_db.py
   ```

3. **Frontend Setup:**
   ```bash
   cd frontend
   npm install
   ```

4. **Start Both Servers:**
   ```bash
   # Use the script
   ./start.sh
   
   # Or manually (two terminals)
   ```

## Access the App

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:5000

### Login Credentials (after seeding):
- **Teacher:** `teacher1` / `password123`
- **Student:** `student1` / `password123`
- **Parent:** `parent1` / `password123`

## Database File

SQLite will create `backend/brightsteps.db` automatically when you first run the app. This file contains all your data.

## Switching to PostgreSQL Later

When you're ready to switch to PostgreSQL, see `SWITCH_TO_POSTGRES.md` for instructions.

**Quick version:**
1. Install PostgreSQL
2. Create database: `createdb brightsteps`
3. Edit `backend/.env`: Change `DATABASE_URL` to PostgreSQL connection string
4. Restart backend

## Troubleshooting

**If backend fails to start:**
- Check Python version: `python3 --version` (need 3.8+)
- Ensure virtual environment is activated: `source venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`

**If frontend fails to start:**
- Check Node version: `node --version` (need 16+)
- Install dependencies: `npm install`

**If port 5000 or 3000 is in use:**
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill

# Kill process on port 3000
lsof -ti:3000 | xargs kill
```

**Database file location:**
- SQLite database: `backend/brightsteps.db`
- You can delete this file to reset the database (then run `python app.py` and `python seed_db.py` again)

## Next Steps

1. ✅ Run `./start.sh` or set up manually
2. ✅ Open http://localhost:3000
3. ✅ Login with sample credentials
4. ✅ Explore the app!

Enjoy BrightSteps! 🚀


