from models.quiz import Quiz
from models.performance import QuizAttempt
from models.user import User
from db import db
import numpy as np
from collections import defaultdict

class CollaborativeFilteringService:
    """
    Collaborative filtering for learning path recommendations
    Based on user-item collaborative filtering approach
    """
    
    def __init__(self):
        self.user_item_matrix = None
        self.user_similarities = None
    
    def build_user_item_matrix(self):
        """
        Build a user-item matrix where:
        - Rows = Users (students)
        - Columns = Quizzes
        - Values = Normalized scores (0-1)
        """
        # Get all students
        students = User.query.filter_by(role='student').all()
        # Get all quizzes
        quizzes = Quiz.query.all()
        
        if not students or not quizzes:
            return None, None
        
        # Create user-item matrix
        user_item_matrix = np.zeros((len(students), len(quizzes)))
        user_ids = [s.id for s in students]
        quiz_ids = [q.id for q in quizzes]
        
        # Fill matrix with normalized scores
        for student in students:
            attempts = QuizAttempt.query.filter_by(user_id=student.id)\
                .filter(QuizAttempt.completed_at.isnot(None))\
                .all()
            
            student_idx = user_ids.index(student.id)
            
            for attempt in attempts:
                if attempt.quiz_id in quiz_ids:
                    quiz_idx = quiz_ids.index(attempt.quiz_id)
                    # Normalize score to 0-1
                    normalized_score = attempt.score / attempt.total_points if attempt.total_points > 0 else 0
                    user_item_matrix[student_idx, quiz_idx] = normalized_score
        
        return user_item_matrix, (user_ids, quiz_ids)
    
    def calculate_user_similarity(self, user_item_matrix):
        """
        Calculate cosine similarity between users
        """
        if user_item_matrix is None or user_item_matrix.shape[0] < 2:
            return None
        
        # Normalize rows (users)
        norms = np.linalg.norm(user_item_matrix, axis=1, keepdims=True)
        norms[norms == 0] = 1  # Avoid division by zero
        normalized_matrix = user_item_matrix / norms
        
        # Calculate cosine similarity
        similarity_matrix = np.dot(normalized_matrix, normalized_matrix.T)
        
        return similarity_matrix
    
    def recommend_for_user(self, user_id, num_recommendations=5):
        """
        Recommend quizzes for a user based on similar users' preferences
        """
        user_item_matrix, (user_ids, quiz_ids) = self.build_user_item_matrix()
        
        if user_item_matrix is None or user_id not in user_ids:
            return []
        
        user_idx = user_ids.index(user_id)
        similarity_matrix = self.calculate_user_similarity(user_item_matrix)
        
        if similarity_matrix is None:
            return []
        
        # Get user's current scores
        user_scores = user_item_matrix[user_idx]
        
        # Find similar users (top 5 most similar)
        user_similarities = similarity_matrix[user_idx]
        similar_user_indices = np.argsort(user_similarities)[::-1][1:6]  # Exclude self
        
        # Calculate predicted scores for unrated quizzes
        predicted_scores = {}
        
        for quiz_idx, quiz_id in enumerate(quiz_ids):
            # Skip if user already attempted this quiz
            if user_scores[quiz_idx] > 0:
                continue
            
            # Weighted average of similar users' scores
            numerator = 0
            denominator = 0
            
            for similar_user_idx in similar_user_indices:
                similarity = user_similarities[similar_user_idx]
                score = user_item_matrix[similar_user_idx, quiz_idx]
                
                if score > 0:  # Only consider quizzes the similar user has attempted
                    numerator += similarity * score
                    denominator += abs(similarity)
            
            if denominator > 0:
                predicted_score = numerator / denominator
                predicted_scores[quiz_id] = predicted_score
        
        # Sort by predicted score and return top recommendations
        recommended_quiz_ids = sorted(
            predicted_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )[:num_recommendations]
        
        return [quiz_id for quiz_id, score in recommended_quiz_ids]
    
    def get_next_lesson_recommendation(self, user_id, current_performance):
        """
        Recommend next lesson based on quiz performance using collaborative filtering
        """
        # Get recommended quizzes
        recommended_quiz_ids = self.recommend_for_user(user_id, num_recommendations=3)
        
        if not recommended_quiz_ids:
            # Fallback: recommend based on weak areas
            weak_subjects = []
            for perf in current_performance:
                if perf.get('score', 0) < 0.7:
                    weak_subjects.append(perf.get('subject'))
            
            if weak_subjects:
                from models.quiz import Quiz
                from models.user import User
                user = User.query.get(user_id)
                quizzes = Quiz.query.filter_by(subject=weak_subjects[0])
                if user and user.grade_level:
                    quizzes = quizzes.filter_by(grade_level=user.grade_level)
                recommended_quiz = quizzes.first()
                if recommended_quiz:
                    return recommended_quiz.id
        
        return recommended_quiz_ids[0] if recommended_quiz_ids else None


