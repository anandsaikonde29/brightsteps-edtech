import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Default to SQLite for easy setup, can override with DATABASE_URL env variable
    # For PostgreSQL: postgresql://username:password@localhost:5432/brightsteps
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///brightsteps.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'your-secret-key-change-in-production')
    JWT_ACCESS_TOKEN_EXPIRES = False

