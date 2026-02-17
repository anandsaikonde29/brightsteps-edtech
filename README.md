# BrightSteps - Personalized Learning Platform

BrightSteps is a full-stack edtech platform for K-12 students that generates personalized learning paths using student performance data from quizzes. The platform features user authentication, a quiz engine, real-time dashboards for students and teachers, ML-based content recommendations, and OpenAI integration for explanation generation.

## Tech Stack

- **Frontend**: Vue.js 3, Vue Router, Pinia, Vite
- **Backend**: Flask, Flask-SQLAlchemy, Flask-JWT-Extended
- **Database**: PostgreSQL
- **ML/AI**: scikit-learn, OpenAI API

## Project Structure

```
brightsteps/
├── backend/
│   ├── app.py                 # Flask application entry point
│   ├── config.py              # Configuration settings
│   ├── db.py                  # Database initialization
│   ├── requirements.txt       # Python dependencies
│   ├── env.example            # Environment variables template
│   ├── models/                # Database models
│   │   ├── user.py
│   │   ├── quiz.py
│   │   ├── performance.py
│   │   └── learning_path.py
│   ├── routes/                # API routes
│   │   ├── auth.py
│   │   ├── quiz.py
│   │   ├── dashboard.py
│   │   ├── ml_recommendations.py
│   │   └── openai_explanation.py
│   └── services/              # Business logic services
│       ├── ml_service.py
│       └── openai_service.py
│
├── frontend/
│   ├── package.json           # Node.js dependencies
│   ├── vite.config.js         # Vite configuration
│   ├── index.html
│   ├── env.example            # Environment variables template
│   └── src/
│       ├── main.js            # Vue app entry point
│       ├── App.vue            # Root component
│       ├── style.css          # Global styles
│       ├── components/        # Reusable components
│       │   └── Navbar.vue
│       ├── views/             # Page components
│       │   ├── Login.vue
│       │   ├── Register.vue
│       │   ├── Dashboard.vue
│       │   ├── Quiz.vue
│       │   ├── QuizList.vue
│       │   └── CreateQuiz.vue
│       ├── router/            # Vue Router configuration
│       │   └── index.js
│       ├── store/             # Pinia stores
│       │   └── auth.js
│       └── services/          # API services
│           └── api.js
│
└── README.md
```

## Features

### For Students
- User registration and login with role-based access
- Browse and take quizzes with multiple-choice questions
- Real-time dashboard with interactive charts and graphs
- Subject-wise performance tracking with visual analytics
- Personalized learning path generation using collaborative filtering
- AI-powered explanations for questions and answers
- Score trend visualization
- Real-time quiz results and performance tracking

### For Teachers
- Create and manage quizzes with multiple questions
- View student performance analytics with charts
- K-means clustering to group students by performance level
- Track quiz completion rates
- Monitor average performance across quizzes
- Student cluster analysis (High Performers, Average Performers, Needs Support)

### For Parents
- Parent role support for monitoring child progress
- Link students to parent accounts (future enhancement)

### AI & ML Features
- **Collaborative Filtering**: Recommends quizzes based on similar students' performance
- **K-means Clustering**: Groups students by performance patterns
- **OpenAI Integration**: 
  - Question explanations
  - Answer feedback
  - Lesson summaries (simplified for students)
  - Study tips generation

### Technical Features
- Mobile-responsive UI design
- Real-time dashboard updates
- Comprehensive error handling
- Database seeding with sample data
- Clean folder structure
- Environment variable configuration

## Quick Start

**Fastest way to get started:**

1. **Setup database:**
   ```bash
   createdb brightsteps
   ```

2. **Start both servers (macOS/Linux):**
   ```bash
   ./start.sh
   ```

3. **Or start both servers (Windows):**
   ```bash
   start.bat
   ```

4. **Or manually (see detailed instructions below):**
   - Backend: `cd backend && python app.py`
   - Frontend: `cd frontend && npm run dev`

For detailed setup instructions, see [LAUNCH_GUIDE.md](./LAUNCH_GUIDE.md)

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- OpenAI API key (optional, for explanation features)

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up PostgreSQL database:**
   ```bash
   # Create database
   createdb brightsteps
   
   # Or using psql:
   psql -U postgres
   CREATE DATABASE brightsteps;
   ```

5. **Configure environment variables:**
   ```bash
   cp env.example .env
   # Edit .env with your database credentials and API keys
   ```

6. **Initialize database and seed sample data:**
   ```bash
   # First run creates tables
   python app.py
   # Press Ctrl+C to stop, then seed data:
   python seed_db.py
   ```

7. **Run the Flask server:**
   ```bash
   python app.py
   ```
   The backend will run on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Configure environment variables:**
   ```bash
   cp env.example .env
   # Edit .env if you need to change the API URL
   ```

4. **Run the development server:**
   ```bash
   npm run dev
   ```
   The frontend will run on `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user info

### Quizzes
- `GET /api/quiz/list` - List all quizzes (filtered by grade/subject)
- `GET /api/quiz/<id>` - Get quiz details
- `POST /api/quiz/create` - Create a new quiz (teacher only)
- `POST /api/quiz/<id>/attempt` - Submit quiz attempt
- `GET /api/quiz/attempts/<id>` - Get attempt details

### Dashboard
- `GET /api/dashboard/student` - Student dashboard data
- `GET /api/dashboard/teacher` - Teacher dashboard data
- `GET /api/dashboard/student/attempts` - Get student's quiz attempts

### ML Recommendations
- `POST /api/ml/generate-learning-path` - Generate personalized learning path (uses collaborative filtering)
- `GET /api/ml/recommend-quizzes` - Get recommended quizzes based on performance
- `PUT /api/ml/update-learning-path/<id>` - Update learning path status

### OpenAI Integration
- `POST /api/openai/explain-question` - Get explanation for a question
- `POST /api/openai/explain-answer` - Get explanation for an answer
- `POST /api/openai/study-tips` - Get study tips for a subject
- `POST /api/openai/generate-lesson-summary` - Generate simplified lesson summary for students

## Database Models

### User
- id, username, email, password_hash, role, grade_level, created_at

### Quiz
- id, title, description, subject, grade_level, created_by, time_limit

### Question
- id, quiz_id, question_text, question_type, points, order

### Option
- id, question_id, option_text, is_correct, order

### QuizAttempt
- id, user_id, quiz_id, started_at, completed_at, score, total_points, time_taken

### Answer
- id, attempt_id, question_id, selected_option_id, is_correct, points_earned

### LearningPath
- id, user_id, title, description, created_at, updated_at

### LearningPathItem
- id, learning_path_id, content_type, content_id, title, description, order, status, lesson_id

### Lesson
- id, title, content, summary, subject, grade_level, order, created_at

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://user:password@localhost:5432/brightsteps
JWT_SECRET_KEY=your-secret-key
OPENAI_API_KEY=your-openai-api-key
FLASK_ENV=development
FLASK_DEBUG=True
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:5000/api
```

## Usage

1. **Register/Login**: Create an account as a student or teacher
2. **Students**: Browse quizzes, take quizzes, view dashboard, generate learning paths
3. **Teachers**: Create quizzes, view analytics, monitor student performance

## Development

### Running in Development Mode

**Backend:**
```bash
cd backend
python app.py
```

**Frontend:**
```bash
cd frontend
npm run dev
```

### Building for Production

**Frontend:**
```bash
cd frontend
npm run build
```

The built files will be in the `dist/` directory.

## Notes

- The ML recommendation service uses scikit-learn for basic recommendation algorithms
- OpenAI integration is optional - the app will use fallback explanations if API key is not provided
- JWT tokens are used for authentication
- CORS is enabled for development (configure appropriately for production)

## License

This project is created for educational purposes.

## Contributing

Feel free to submit issues and enhancement requests!

