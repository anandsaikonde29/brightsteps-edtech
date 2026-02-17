from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.quiz import Quiz, Question, Option
from models.performance import QuizAttempt, Answer
from models.user import User
from db import db
from datetime import datetime

quiz_bp = Blueprint('quiz', __name__)

@quiz_bp.route('/create', methods=['POST'])
@jwt_required()
def create_quiz():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if user.role != 'teacher':
            return jsonify({'error': 'Only teachers can create quizzes'}), 403
        
        data = request.get_json()
        
        quiz = Quiz(
            title=data['title'],
            description=data.get('description'),
            subject=data['subject'],
            grade_level=data['grade_level'],
            created_by=user_id,
            time_limit=data.get('time_limit')
        )
        
        db.session.add(quiz)
        db.session.flush()
        
        # Add questions
        for q_data in data.get('questions', []):
            question = Question(
                quiz_id=quiz.id,
                question_text=q_data['question_text'],
                question_type=q_data.get('question_type', 'multiple_choice'),
                points=q_data.get('points', 1),
                order=q_data.get('order', 0)
            )
            db.session.add(question)
            db.session.flush()
            
            # Add options
            for opt_data in q_data.get('options', []):
                option = Option(
                    question_id=question.id,
                    option_text=opt_data['option_text'],
                    is_correct=opt_data.get('is_correct', False),
                    order=opt_data.get('order', 0)
                )
                db.session.add(option)
        
        db.session.commit()
        
        return jsonify({
            'message': 'Quiz created successfully',
            'quiz': quiz.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@quiz_bp.route('/list', methods=['GET'])
@jwt_required()
def list_quizzes():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        grade_level = request.args.get('grade_level', type=int)
        subject = request.args.get('subject')
        
        query = Quiz.query
        
        if user.role == 'student' and user.grade_level:
            query = query.filter_by(grade_level=user.grade_level)
        elif grade_level:
            query = query.filter_by(grade_level=grade_level)
        
        if subject:
            query = query.filter_by(subject=subject)
        
        quizzes = query.all()
        
        return jsonify({
            'quizzes': [quiz.to_dict() for quiz in quizzes]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@quiz_bp.route('/<int:quiz_id>', methods=['GET'])
@jwt_required()
def get_quiz(quiz_id):
    try:
        quiz = Quiz.query.get_or_404(quiz_id)
        
        # For students, don't include correct answers
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        quiz_dict = quiz.to_dict()
        questions = []
        
        for question in quiz.questions:
            q_dict = question.to_dict()
            if user.role == 'student':
                # Remove is_correct flag for students
                for opt in q_dict['options']:
                    opt.pop('is_correct', None)
            questions.append(q_dict)
        
        quiz_dict['questions'] = sorted(questions, key=lambda x: x['order'])
        
        return jsonify({'quiz': quiz_dict}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@quiz_bp.route('/<int:quiz_id>/attempt', methods=['POST'])
@jwt_required()
def submit_quiz_attempt(quiz_id):
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        quiz = Quiz.query.get_or_404(quiz_id)
        
        # Create attempt
        attempt = QuizAttempt(
            user_id=user_id,
            quiz_id=quiz_id,
            started_at=datetime.fromisoformat(data.get('started_at', datetime.utcnow().isoformat()))
        )
        db.session.add(attempt)
        db.session.flush()
        
        total_points = 0
        earned_points = 0
        
        # Process answers
        for answer_data in data.get('answers', []):
            question = Question.query.get(answer_data['question_id'])
            if not question:
                continue
            
            selected_option = None
            is_correct = False
            points_earned = 0
            
            if answer_data.get('selected_option_id'):
                selected_option = Option.query.get(answer_data['selected_option_id'])
                if selected_option and selected_option.is_correct:
                    is_correct = True
                    points_earned = question.points
            
            total_points += question.points
            
            answer = Answer(
                attempt_id=attempt.id,
                question_id=question.id,
                selected_option_id=selected_option.id if selected_option else None,
                is_correct=is_correct,
                points_earned=points_earned
            )
            db.session.add(answer)
            earned_points += points_earned
        
        # Calculate time taken
        started_at = attempt.started_at
        completed_at = datetime.utcnow()
        time_taken = int((completed_at - started_at).total_seconds())
        
        attempt.completed_at = completed_at
        attempt.score = earned_points
        attempt.total_points = total_points
        attempt.time_taken = time_taken
        
        db.session.commit()
        
        return jsonify({
            'message': 'Quiz submitted successfully',
            'attempt': attempt.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@quiz_bp.route('/attempts/<int:attempt_id>', methods=['GET'])
@jwt_required()
def get_attempt_details(attempt_id):
    try:
        user_id = get_jwt_identity()
        attempt = QuizAttempt.query.get_or_404(attempt_id)
        
        if attempt.user_id != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        attempt_dict = attempt.to_dict()
        attempt_dict['answers'] = [answer.to_dict() for answer in attempt.answers]
        
        return jsonify({'attempt': attempt_dict}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

