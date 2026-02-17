from models.user import User
from models.quiz import Quiz
from models.performance import QuizAttempt
from db import db
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from collections import defaultdict

class ClusteringService:
    """
    K-means clustering service for grouping students by performance
    """
    
    def __init__(self, n_clusters=3):
        self.n_clusters = n_clusters
        self.scaler = StandardScaler()
        self.kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    
    def extract_student_features(self, student_id):
        """
        Extract features for a student:
        - Average score across all quizzes
        - Number of quizzes attempted
        - Average time per quiz
        - Subject-wise performance (Math, Science, English, History)
        """
        attempts = QuizAttempt.query.filter_by(user_id=student_id)\
            .filter(QuizAttempt.completed_at.isnot(None))\
            .all()
        
        if not attempts:
            return None
        
        # Calculate average score
        total_score = sum(a.score for a in attempts if a.total_points)
        total_points = sum(a.total_points for a in attempts if a.total_points)
        avg_score = total_score / total_points if total_points > 0 else 0
        
        # Number of attempts
        num_attempts = len(attempts)
        
        # Average time per quiz
        times = [a.time_taken for a in attempts if a.time_taken]
        avg_time = np.mean(times) if times else 0
        
        # Subject-wise performance
        subject_scores = defaultdict(list)
        for attempt in attempts:
            quiz = Quiz.query.get(attempt.quiz_id)
            if quiz:
                score = attempt.score / attempt.total_points if attempt.total_points else 0
                subject_scores[quiz.subject].append(score)
        
        # Average scores per subject (default to 0 if no data)
        math_score = np.mean(subject_scores['Math']) if subject_scores['Math'] else 0
        science_score = np.mean(subject_scores['Science']) if subject_scores['Science'] else 0
        english_score = np.mean(subject_scores['English']) if subject_scores['English'] else 0
        history_score = np.mean(subject_scores['History']) if subject_scores['History'] else 0
        
        return np.array([
            avg_score,
            num_attempts / 10.0,  # Normalize
            avg_time / 3600.0,  # Convert to hours
            math_score,
            science_score,
            english_score,
            history_score
        ])
    
    def cluster_students(self, teacher_id=None):
        """
        Cluster students by performance level using K-means
        Returns clusters with student assignments
        """
        # Get all students or students for a specific teacher
        if teacher_id:
            # Get students who have attempted quizzes created by this teacher
            quizzes = Quiz.query.filter_by(created_by=teacher_id).all()
            quiz_ids = [q.id for q in quizzes]
            
            attempts = QuizAttempt.query.filter(QuizAttempt.quiz_id.in_(quiz_ids)).all()
            student_ids = list(set([a.user_id for a in attempts]))
            students = User.query.filter(User.id.in_(student_ids)).filter_by(role='student').all()
        else:
            students = User.query.filter_by(role='student').all()
        
        if len(students) < self.n_clusters:
            # Not enough students to cluster
            return {
                'clusters': [],
                'labels': {},
                'centers': []
            }
        
        # Extract features for all students
        features = []
        student_ids = []
        
        for student in students:
            feature_vector = self.extract_student_features(student.id)
            if feature_vector is not None:
                features.append(feature_vector)
                student_ids.append(student.id)
        
        if len(features) < self.n_clusters:
            return {
                'clusters': [],
                'labels': {},
                'centers': []
            }
        
        # Convert to numpy array
        X = np.array(features)
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Perform K-means clustering
        labels = self.kmeans.fit_predict(X_scaled)
        centers = self.kmeans.cluster_centers_
        
        # Group students by cluster
        clusters = defaultdict(list)
        student_labels = {}
        
        for idx, student_id in enumerate(student_ids):
            cluster_id = int(labels[idx])
            clusters[cluster_id].append(student_id)
            student_labels[student_id] = cluster_id
        
        # Calculate cluster statistics
        cluster_stats = {}
        for cluster_id, student_list in clusters.items():
            cluster_features = X_scaled[labels == cluster_id]
            cluster_stats[cluster_id] = {
                'count': len(student_list),
                'avg_score': float(np.mean([X[idx][0] for idx, sid in enumerate(student_ids) if sid in student_list])),
                'avg_attempts': float(np.mean([X[idx][1] * 10 for idx, sid in enumerate(student_ids) if sid in student_list]))
            }
        
        return {
            'clusters': dict(clusters),
            'labels': student_labels,
            'centers': centers.tolist(),
            'stats': cluster_stats
        }
    
    def get_cluster_name(self, cluster_id, cluster_stats):
        """
        Assign meaningful names to clusters based on performance
        """
        if cluster_id not in cluster_stats:
            return f'Cluster {cluster_id + 1}'
        
        avg_score = cluster_stats[cluster_id]['avg_score']
        
        if avg_score >= 0.8:
            return 'High Performers'
        elif avg_score >= 0.6:
            return 'Average Performers'
        else:
            return 'Needs Support'


