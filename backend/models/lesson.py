from db import db
from datetime import datetime

class Lesson(db.Model):
    __tablename__ = 'lessons'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    summary = db.Column(db.Text, nullable=True)  # AI-generated summary
    subject = db.Column(db.String(50), nullable=False)
    grade_level = db.Column(db.Integer, nullable=False)
    order = db.Column(db.Integer, nullable=False)  # Order in learning path
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    learning_path_items = db.relationship('LearningPathItem', backref='lesson', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'summary': self.summary,
            'subject': self.subject,
            'grade_level': self.grade_level,
            'order': self.order,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


