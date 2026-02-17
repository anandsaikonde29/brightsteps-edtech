# Quick Setup Guide

## Initial Setup Steps

### 1. Database Setup

```bash
# Create PostgreSQL database
createdb brightsteps

# Or using psql:
psql -U postgres
CREATE DATABASE brightsteps;
\q
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp env.example .env

# Edit .env with your settings:
# DATABASE_URL=postgresql://username:password@localhost:5432/brightsteps
# JWT_SECRET_KEY=your-secret-key-here
# OPENAI_API_KEY=your-openai-key-here (optional)

# Run the server
python app.py
```

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env file (optional, defaults work for development)
cp env.example .env

# Run development server
npm run dev
```

### 4. Access the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- API Health Check: http://localhost:5000/

## First User Registration

1. Navigate to http://localhost:3000
2. Click "Register here"
3. Create a teacher account to start creating quizzes
4. Create student accounts to take quizzes

## Testing the Application

### As a Teacher:
1. Register/Login as teacher
2. Create a quiz from the dashboard
3. View analytics and student performance

### As a Student:
1. Register/Login as student (select grade level)
2. Browse available quizzes
3. Take a quiz
4. View dashboard with performance stats
5. Generate a personalized learning path

## Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running
- Check DATABASE_URL in backend/.env
- Verify database exists: `psql -l` to list databases

### Port Already in Use
- Backend: Change port in `app.py` (default: 5000)
- Frontend: Change port in `vite.config.js` (default: 3000)

### Module Import Errors
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

### CORS Issues
- Backend CORS is configured for development
- For production, update CORS settings in `app.py`


