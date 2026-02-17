# BrightSteps Launch Guide

Complete guide to running the BrightSteps application locally.

## Prerequisites

Before starting, ensure you have:
- **Python 3.8+** installed
- **Node.js 16+** and npm installed
- **PostgreSQL 12+** installed and running
- **OpenAI API Key** (optional, for AI features)

## Quick Start

### Step 1: Database Setup

1. **Create PostgreSQL database:**
   ```bash
   # Using psql
   psql -U postgres
   CREATE DATABASE brightsteps;
   \q
   
   # Or using createdb command
   createdb brightsteps
   ```

2. **Verify database exists:**
   ```bash
   psql -U postgres -l | grep brightsteps
   ```

### Step 2: Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment:**
   ```bash
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   
   # Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   # Copy example file
   cp env.example .env
   
   # Edit .env file with your settings:
   # DATABASE_URL=postgresql://username:password@localhost:5432/brightsteps
   # JWT_SECRET_KEY=your-secret-key-change-in-production
   # OPENAI_API_KEY=your-openai-api-key (optional)
   ```

   **Example .env file:**
   ```
   DATABASE_URL=postgresql://postgres:password@localhost:5432/brightsteps
   JWT_SECRET_KEY=my-super-secret-jwt-key-change-in-production
   OPENAI_API_KEY=sk-...your-key-here
   FLASK_ENV=development
   FLASK_DEBUG=True
   ```

5. **Initialize database and seed sample data:**
   ```bash
   # First run creates tables
   python app.py
   # Press Ctrl+C to stop
   
   # Then seed with sample data
   python seed_db.py
   ```

6. **Start the backend server:**
   ```bash
   python app.py
   ```
   
   The backend will run on **http://localhost:5000**
   
   You should see:
   ```
   * Running on http://127.0.0.1:5000
   * Debug mode: on
   ```

### Step 3: Frontend Setup

1. **Open a new terminal and navigate to frontend:**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

3. **Configure environment variables (optional):**
   ```bash
   # Copy example file
   cp env.example .env
   
   # Edit if needed (defaults work for local development)
   # VITE_API_URL=http://localhost:5000/api
   ```

4. **Start the frontend development server:**
   ```bash
   npm run dev
   ```
   
   The frontend will run on **http://localhost:3000**
   
   You should see:
   ```
   VITE v5.x.x  ready in xxx ms
   ➜  Local:   http://localhost:3000/
   ```

### Step 4: Access the Application

1. **Open your browser and navigate to:**
   ```
   http://localhost:3000
   ```

2. **Login with sample credentials:**
   - **Teacher:** `teacher1` / `password123`
   - **Student:** `student1` / `password123`
   - **Parent:** `parent1` / `password123`

## Running Both Servers Together

### Option 1: Two Terminal Windows

**Terminal 1 (Backend):**
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
python app.py
```

**Terminal 2 (Frontend):**
```bash
cd frontend
npm run dev
```

### Option 2: Using a Process Manager (Recommended)

**Install concurrently:**
```bash
npm install -g concurrently
```

**Create a start script** (`start.sh` for macOS/Linux or `start.bat` for Windows):

**start.sh:**
```bash
#!/bin/bash
cd backend
source venv/bin/activate
python app.py &
BACKEND_PID=$!

cd ../frontend
npm run dev &
FRONTEND_PID=$!

echo "Backend PID: $BACKEND_PID"
echo "Frontend PID: $FRONTEND_PID"
echo "Press Ctrl+C to stop both servers"

wait
```

**start.bat (Windows):**
```batch
@echo off
start "Backend" cmd /k "cd backend && venv\Scripts\activate && python app.py"
timeout /t 3
start "Frontend" cmd /k "cd frontend && npm run dev"
```

## Verification Checklist

- [ ] PostgreSQL is running
- [ ] Database `brightsteps` exists
- [ ] Backend `.env` file is configured
- [ ] Backend server is running on port 5000
- [ ] Frontend server is running on port 3000
- [ ] Can access http://localhost:3000
- [ ] Can login with sample credentials
- [ ] Database has been seeded with sample data

## Troubleshooting

### Backend Issues

**Database Connection Error:**
```
Error: connection to server at "localhost" (::1), port 5432 failed
```
- **Solution:** Ensure PostgreSQL is running: `pg_isready` or check service status
- Verify DATABASE_URL in `.env` matches your PostgreSQL credentials

**Module Not Found:**
```
ModuleNotFoundError: No module named 'flask'
```
- **Solution:** Ensure virtual environment is activated and dependencies installed:
  ```bash
  source venv/bin/activate
  pip install -r requirements.txt
  ```

**Port Already in Use:**
```
OSError: [Errno 48] Address already in use
```
- **Solution:** Change port in `app.py` or kill the process using port 5000:
  ```bash
  lsof -ti:5000 | xargs kill  # macOS/Linux
  ```

### Frontend Issues

**npm install fails:**
- **Solution:** Clear cache and reinstall:
  ```bash
  rm -rf node_modules package-lock.json
  npm install
  ```

**Port 3000 in use:**
- **Solution:** Change port in `vite.config.js` or kill process:
  ```bash
  lsof -ti:3000 | xargs kill  # macOS/Linux
  ```

**API Connection Error:**
- **Solution:** Verify backend is running and `VITE_API_URL` in frontend `.env` is correct

### Database Issues

**Tables not created:**
- **Solution:** Run `python app.py` once to create tables, then stop and run `python seed_db.py`

**Seed script fails:**
- **Solution:** Ensure tables exist first by running `app.py`, then run seed script

## Development Workflow

1. **Make changes to backend:**
   - Flask auto-reloads on file changes
   - Check terminal for errors

2. **Make changes to frontend:**
   - Vite hot-reloads on file changes
   - Check browser console for errors

3. **Database changes:**
   - Update models in `backend/models/`
   - Restart backend to apply changes
   - Re-run seed script if needed

## Production Deployment

For production deployment:

1. **Backend:**
   - Set `FLASK_ENV=production`
   - Use a production WSGI server (gunicorn, uWSGI)
   - Set strong `JWT_SECRET_KEY`
   - Configure proper CORS settings

2. **Frontend:**
   - Build for production: `npm run build`
   - Serve `dist/` folder with a web server (nginx, Apache)
   - Update API URL to production backend

3. **Database:**
   - Use managed PostgreSQL service
   - Set up proper backups
   - Use connection pooling

## Next Steps

- Explore the student dashboard
- Create quizzes as a teacher
- Take quizzes as a student
- Generate learning paths
- View student clusters (teacher dashboard)
- Test OpenAI features (if API key configured)

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review error messages in terminal/browser console
3. Verify all prerequisites are met
4. Check that all environment variables are set correctly

Happy learning with BrightSteps! 🚀


