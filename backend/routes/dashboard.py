from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import User
from models.quiz import Quiz
from models.performance import QuizAttempt, Performance
from models.learning_path import LearningPath
from db import db
from sqlalchemy import func, desc
from datetime import datetime, timedelta
from services.clustering_service import ClusteringService

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/student', methods=['GET'])
@jwt_required()
def student_dashboard():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if user.role != 'student':
            return jsonify({'error': 'This endpoint is for students only'}), 403
        
        # Get recent quiz attempts
        recent_attempts = QuizAttempt.query.filter_by(user_id=user_id)\
            .order_by(desc(QuizAttempt.completed_at))\
            .limit(10)\
            .all()
        
        # Get performance statistics
        total_attempts = QuizAttempt.query.filter_by(user_id=user_id).count()
        completed_attempts = QuizAttempt.query.filter_by(user_id=user_id)\
            .filter(QuizAttempt.completed_at.isnot(None)).count()
        
        # Calculate average score
        avg_score_result = db.session.query(func.avg(QuizAttempt.score / QuizAttempt.total_points * 100))\
            .filter_by(user_id=user_id)\
            .filter(QuizAttempt.completed_at.isnot(None))\
            .scalar()
        
        avg_score = round(avg_score_result, 2) if avg_score_result else 0
        
        # Get subject-wise performance
        subject_performance = db.session.query(
            Quiz.subject,
            func.avg(QuizAttempt.score / QuizAttempt.total_points * 100).label('avg_score'),
            func.count(QuizAttempt.id).label('attempt_count')
        ).join(QuizAttempt, Quiz.id == QuizAttempt.quiz_id)\
         .filter(QuizAttempt.user_id == user_id)\
         .filter(QuizAttempt.completed_at.isnot(None))\
         .group_by(Quiz.subject)\
         .all()
        
        # Get learning paths
        learning_paths = LearningPath.query.filter_by(user_id=user_id).all()
        
        # Get recent activity (last 7 days)
        week_ago = datetime.utcnow() - timedelta(days=7)
        recent_activity = QuizAttempt.query.filter_by(user_id=user_id)\
            .filter(QuizAttempt.completed_at >= week_ago)\
            .count()
        
        return jsonify({
            'user': user.to_dict(),
            'statistics': {
                'total_attempts': total_attempts,
                'completed_attempts': completed_attempts,
                'average_score': avg_score,
                'recent_activity_count': recent_activity
            },
            'subject_performance': [
                {
                    'subject': sp.subject,
                    'average_score': round(sp.avg_score, 2),
                    'attempt_count': sp.attempt_count
                }
                for sp in subject_performance
            ],
            'recent_attempts': [attempt.to_dict() for attempt in recent_attempts],
            'learning_paths': [lp.to_dict() for lp in learning_paths]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/teacher', methods=['GET'])
@jwt_required()
def teacher_dashboard():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if user.role != 'teacher':
            return jsonify({'error': 'This endpoint is for teachers only'}), 403
        
        # Get teacher's quizzes
        quizzes = Quiz.query.filter_by(created_by=user_id).all()
        
        # Get total students
        total_students = User.query.filter_by(role='student').count()
        
        # Get total quiz attempts across all quizzes
        total_attempts = QuizAttempt.query.join(Quiz)\
            .filter(Quiz.created_by == user_id)\
            .count()
        
        # Get average performance across all quizzes
        avg_performance = db.session.query(
            func.avg(QuizAttempt.score / QuizAttempt.total_points * 100)
        ).join(Quiz)\
         .filter(Quiz.created_by == user_id)\
         .filter(QuizAttempt.completed_at.isnot(None))\
         .scalar()
        
        avg_performance = round(avg_performance, 2) if avg_performance else 0
        
        # Get quiz performance breakdown
        quiz_performance = []
        for quiz in quizzes:
            attempts = QuizAttempt.query.filter_by(quiz_id=quiz.id)\
                .filter(QuizAttempt.completed_at.isnot(None))\
                .all()
            
            if attempts:
                avg_score = sum(a.score / a.total_points * 100 for a in attempts) / len(attempts)
                quiz_performance.append({
                    'quiz_id': quiz.id,
                    'quiz_title': quiz.title,
                    'attempt_count': len(attempts),
                    'average_score': round(avg_score, 2)
                })
        
        # Get recent attempts
        recent_attempts = QuizAttempt.query.join(Quiz)\
            .filter(Quiz.created_by == user_id)\
            .order_by(desc(QuizAttempt.completed_at))\
            .limit(10)\
            .all()
        
        # Get student clusters using K-means
        clustering_service = ClusteringService(n_clusters=3)
        clusters_data = clustering_service.cluster_students(teacher_id=user_id)
        
        # Format cluster data
        formatted_clusters = []
        if clusters_data.get('clusters'):
            for cluster_id, student_ids in clusters_data['clusters'].items():
                students = User.query.filter(User.id.in_(student_ids)).all()
                cluster_name = clustering_service.get_cluster_name(
                    cluster_id, 
                    clusters_data.get('stats', {})
                )
                formatted_clusters.append({
                    'cluster_id': cluster_id,
                    'name': cluster_name,
                    'student_count': len(student_ids),
                    'students': [s.to_dict() for s in students],
                    'stats': clusters_data.get('stats', {}).get(cluster_id, {})
                })
        
        return jsonify({
            'user': user.to_dict(),
            'statistics': {
                'total_quizzes': len(quizzes),
                'total_students': total_students,
                'total_attempts': total_attempts,
                'average_performance': avg_performance
            },
            'quizzes': [quiz.to_dict() for quiz in quizzes],
            'quiz_performance': quiz_performance,
            'recent_attempts': [attempt.to_dict() for attempt in recent_attempts],
            'student_clusters': formatted_clusters
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/student/attempts', methods=['GET'])
@jwt_required()
def get_student_attempts():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if user.role != 'student':
            return jsonify({'error': 'This endpoint is for students only'}), 403
        
        quiz_id = request.args.get('quiz_id', type=int)
        
        query = QuizAttempt.query.filter_by(user_id=user_id)
        
        if quiz_id:
            query = query.filter_by(quiz_id=quiz_id)
        
        attempts = query.order_by(desc(QuizAttempt.completed_at)).all()
        
        return jsonify({
            'attempts': [attempt.to_dict() for attempt in attempts]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

