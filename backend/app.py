from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_migrate import Migrate
from config import Config
from db import db

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
jwt = JWTManager(app)
migrate = Migrate(app, db)
CORS(app)

# Import models (after db initialization)
from models.user import User
from models.quiz import Quiz, Question, Option
from models.performance import Performance, QuizAttempt, Answer
from models.learning_path import LearningPath, LearningPathItem
from models.lesson import Lesson

# Import routes
from routes.auth import auth_bp
from routes.quiz import quiz_bp
from routes.dashboard import dashboard_bp
from routes.ml_recommendations import ml_bp
from routes.openai_explanation import openai_bp

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(quiz_bp, url_prefix='/api/quiz')
app.register_blueprint(dashboard_bp, url_prefix='/api/dashboard')
app.register_blueprint(ml_bp, url_prefix='/api/ml')
app.register_blueprint(openai_bp, url_prefix='/api/openai')

@app.route('/')
def health_check():
    return {'status': 'ok', 'message': 'BrightSteps API is running'}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)

