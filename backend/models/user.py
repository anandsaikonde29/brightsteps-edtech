from db import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'student', 'teacher', or 'parent'
    grade_level = db.Column(db.Integer, nullable=True)  # For students
    parent_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)  # For students linked to parents
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    quiz_attempts = db.relationship('QuizAttempt', backref='user', lazy=True)
    performances = db.relationship('Performance', backref='user', lazy=True)
    learning_paths = db.relationship('LearningPath', backref='user', lazy=True)
    children = db.relationship('User', backref=db.backref('parent', remote_side=[id]), lazy=True)  # For parents
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'grade_level': self.grade_level,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

