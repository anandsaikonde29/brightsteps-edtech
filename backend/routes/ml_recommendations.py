from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import User
from models.quiz import Quiz
from models.performance import QuizAttempt, Performance
from models.learning_path import LearningPath, LearningPathItem
from db import db
from services.ml_service import MLRecommendationService
from sqlalchemy import func

ml_bp = Blueprint('ml', __name__)
ml_service = MLRecommendationService()

@ml_bp.route('/generate-learning-path', methods=['POST'])
@jwt_required()
def generate_learning_path():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if user.role != 'student':
            return jsonify({'error': 'This endpoint is for students only'}), 403
        
        # Get user's performance data
        attempts = QuizAttempt.query.filter_by(user_id=user_id)\
            .filter(QuizAttempt.completed_at.isnot(None))\
            .all()
        
        if not attempts:
            return jsonify({'error': 'No quiz attempts found. Complete some quizzes first.'}), 400
        
        # Prepare data for ML model
        performance_data = []
        for attempt in attempts:
            quiz = Quiz.query.get(attempt.quiz_id)
            performance_data.append({
                'subject': quiz.subject,
                'score': attempt.score / attempt.total_points if attempt.total_points else 0,
                'grade_level': quiz.grade_level
            })
        
        # Generate recommendations using ML service
        recommendations = ml_service.generate_recommendations(user_id, performance_data)
        
        # Create learning path
        learning_path = LearningPath(
            user_id=user_id,
            title=recommendations.get('title', 'Personalized Learning Path'),
            description=recommendations.get('description', 'AI-generated learning path based on your performance')
        )
        db.session.add(learning_path)
        db.session.flush()
        
        # Add learning path items
        for idx, item_data in enumerate(recommendations.get('items', [])):
            path_item = LearningPathItem(
                learning_path_id=learning_path.id,
                content_type=item_data.get('content_type', 'quiz'),
                content_id=item_data.get('content_id', 0),
                title=item_data.get('title', ''),
                description=item_data.get('description'),
                order=idx + 1,
                status='pending'
            )
            db.session.add(path_item)
        
        db.session.commit()
        
        return jsonify({
            'message': 'Learning path generated successfully',
            'learning_path': learning_path.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@ml_bp.route('/recommend-quizzes', methods=['GET'])
@jwt_required()
def recommend_quizzes():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if user.role != 'student':
            return jsonify({'error': 'This endpoint is for students only'}), 403
        
        # Get user's weak areas
        weak_subjects = ml_service.identify_weak_areas(user_id)
        
        # Get recommended quizzes
        recommended_quizzes = []
        
        for subject in weak_subjects:
            quizzes = Quiz.query.filter_by(subject=subject)\
                .filter_by(grade_level=user.grade_level)\
                .limit(3)\
                .all()
            
            for quiz in quizzes:
                # Check if user hasn't attempted this quiz yet
                existing_attempt = QuizAttempt.query.filter_by(
                    user_id=user_id,
                    quiz_id=quiz.id
                ).first()
                
                if not existing_attempt:
                    recommended_quizzes.append(quiz.to_dict())
        
        return jsonify({
            'weak_areas': weak_subjects,
            'recommended_quizzes': recommended_quizzes[:10]  # Limit to 10
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ml_bp.route('/update-learning-path/<int:path_id>', methods=['PUT'])
@jwt_required()
def update_learning_path(path_id):
    try:
        user_id = get_jwt_identity()
        learning_path = LearningPath.query.get_or_404(path_id)
        
        if learning_path.user_id != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        data = request.get_json()
        
        if 'item_id' in data and 'status' in data:
            item = LearningPathItem.query.get(data['item_id'])
            if item and item.learning_path_id == learning_path.id:
                item.status = data['status']
                if data['status'] == 'completed':
                    from datetime import datetime
                    item.completed_at = datetime.utcnow()
        
        db.session.commit()
        
        return jsonify({
            'message': 'Learning path updated successfully',
            'learning_path': learning_path.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

