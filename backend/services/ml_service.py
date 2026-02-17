from models.quiz import Quiz
from models.performance import QuizAttempt
from db import db
from sqlalchemy import func
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from services.collaborative_filtering import CollaborativeFilteringService

class MLRecommendationService:
    def __init__(self):
        self.scaler = StandardScaler()
        self.cf_service = CollaborativeFilteringService()
    
    def generate_recommendations(self, user_id, performance_data):
        """
        Generate personalized learning path recommendations based on performance data
        """
        if not performance_data:
            return self._get_default_recommendations()
        
        # Analyze performance by subject
        subject_scores = {}
        for data in performance_data:
            subject = data['subject']
            if subject not in subject_scores:
                subject_scores[subject] = []
            subject_scores[subject].append(data['score'])
        
        # Calculate average scores per subject
        subject_averages = {
            subject: np.mean(scores)
            for subject, scores in subject_scores.items()
        }
        
        # Identify weak areas (subjects with score < 0.7)
        weak_subjects = [
            subject for subject, avg_score in subject_averages.items()
            if avg_score < 0.7
        ]
        
        # Get user's grade level
        user_attempts = QuizAttempt.query.filter_by(user_id=user_id).first()
        grade_level = None
        if user_attempts:
            quiz = Quiz.query.get(user_attempts.quiz_id)
            grade_level = quiz.grade_level if quiz else None
        
        # Use collaborative filtering to get recommendations
        recommended_quiz_ids = self.cf_service.recommend_for_user(user_id, num_recommendations=5)
        
        # Generate learning path items
        items = []
        
        # Add collaborative filtering recommendations
        for quiz_id in recommended_quiz_ids[:3]:
            quiz = Quiz.query.get(quiz_id)
            if quiz:
                items.append({
                    'content_type': 'quiz',
                    'content_id': quiz.id,
                    'title': f'Recommended: {quiz.title}',
                    'description': f'Based on similar students\' performance'
                })
        
        # Add quizzes for weak subjects
        for subject in weak_subjects[:3]:  # Focus on top 3 weak areas
            quizzes = Quiz.query.filter_by(subject=subject)
            if grade_level:
                quizzes = quizzes.filter_by(grade_level=grade_level)
            quizzes = quizzes.limit(2).all()
            
            for quiz in quizzes:
                # Avoid duplicates
                if quiz.id not in recommended_quiz_ids:
                    items.append({
                        'content_type': 'quiz',
                        'content_id': quiz.id,
                        'title': f'{subject} Practice: {quiz.title}',
                        'description': f'Improve your {subject} skills with this quiz'
                    })
        
        # If no weak subjects, recommend advanced topics
        if not weak_subjects and not recommended_quiz_ids:
            items = self._get_advanced_recommendations(grade_level)
        
        return {
            'title': 'Personalized Learning Path',
            'description': f'Focus on improving {", ".join(weak_subjects) if weak_subjects else "advanced topics"}',
            'items': items[:10]  # Limit to 10 items
        }
    
    def identify_weak_areas(self, user_id):
        """
        Identify subjects where the user is performing poorly
        """
        attempts = QuizAttempt.query.filter_by(user_id=user_id)\
            .filter(QuizAttempt.completed_at.isnot(None))\
            .all()
        
        if not attempts:
            return []
        
        subject_scores = {}
        for attempt in attempts:
            quiz = Quiz.query.get(attempt.quiz_id)
            if quiz:
                subject = quiz.subject
                score = attempt.score / attempt.total_points if attempt.total_points else 0
                
                if subject not in subject_scores:
                    subject_scores[subject] = []
                subject_scores[subject].append(score)
        
        # Calculate averages and identify weak areas
        weak_areas = []
        for subject, scores in subject_scores.items():
            avg_score = np.mean(scores)
            if avg_score < 0.7:  # Threshold for weak area
                weak_areas.append(subject)
        
        return weak_areas
    
    def _get_default_recommendations(self):
        """
        Return default recommendations when no performance data is available
        """
        return {
            'title': 'Getting Started',
            'description': 'Complete some quizzes to get personalized recommendations',
            'items': []
        }
    
    def _get_advanced_recommendations(self, grade_level):
        """
        Get advanced topic recommendations for high-performing students
        """
        items = []
        # This would typically query for advanced quizzes
        # For now, return empty list
        return items

