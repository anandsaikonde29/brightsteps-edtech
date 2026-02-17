from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.quiz import Question, Option
from models.lesson import Lesson
from services.openai_service import OpenAIExplanationService
import os

openai_bp = Blueprint('openai', __name__)
openai_service = OpenAIExplanationService()

@openai_bp.route('/explain-question', methods=['POST'])
@jwt_required()
def explain_question():
    try:
        data = request.get_json()
        question_id = data.get('question_id')
        
        if not question_id:
            return jsonify({'error': 'question_id is required'}), 400
        
        question = Question.query.get_or_404(question_id)
        
        # Get correct answer
        correct_option = Option.query.filter_by(
            question_id=question_id,
            is_correct=True
        ).first()
        
        if not correct_option:
            return jsonify({'error': 'No correct answer found for this question'}), 404
        
        # Generate explanation using OpenAI
        explanation = openai_service.generate_explanation(
            question_text=question.question_text,
            correct_answer=correct_option.option_text,
            subject=getattr(question.quiz, 'subject', 'General')
        )
        
        return jsonify({
            'question_id': question_id,
            'explanation': explanation
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@openai_bp.route('/explain-answer', methods=['POST'])
@jwt_required()
def explain_answer():
    try:
        data = request.get_json()
        question_id = data.get('question_id')
        selected_option_id = data.get('selected_option_id')
        
        if not question_id or not selected_option_id:
            return jsonify({'error': 'question_id and selected_option_id are required'}), 400
        
        question = Question.query.get_or_404(question_id)
        selected_option = Option.query.get_or_404(selected_option_id)
        correct_option = Option.query.filter_by(
            question_id=question_id,
            is_correct=True
        ).first()
        
        if not correct_option:
            return jsonify({'error': 'No correct answer found'}), 404
        
        is_correct = selected_option.is_correct
        
        # Generate explanation
        explanation = openai_service.explain_answer(
            question_text=question.question_text,
            selected_answer=selected_option.option_text,
            correct_answer=correct_option.option_text,
            is_correct=is_correct,
            subject=getattr(question.quiz, 'subject', 'General')
        )
        
        return jsonify({
            'question_id': question_id,
            'is_correct': is_correct,
            'explanation': explanation
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@openai_bp.route('/study-tips', methods=['POST'])
@jwt_required()
def get_study_tips():
    try:
        data = request.get_json()
        subject = data.get('subject')
        grade_level = data.get('grade_level')
        
        if not subject:
            return jsonify({'error': 'subject is required'}), 400
        
        tips = openai_service.generate_study_tips(subject, grade_level)
        
        return jsonify({
            'subject': subject,
            'grade_level': grade_level,
            'tips': tips
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@openai_bp.route('/generate-lesson-summary', methods=['POST'])
@jwt_required()
def generate_lesson_summary():
    try:
        data = request.get_json()
        lesson_id = data.get('lesson_id')
        content = data.get('content')
        grade_level = data.get('grade_level')
        
        if not lesson_id and not content:
            return jsonify({'error': 'lesson_id or content is required'}), 400
        
        # Get lesson if lesson_id provided
        lesson_content = content
        if lesson_id:
            lesson = Lesson.query.get_or_404(lesson_id)
            lesson_content = lesson.content
            grade_level = lesson.grade_level
        
        # Generate simplified summary using OpenAI
        summary = openai_service.generate_lesson_summary(lesson_content, grade_level)
        
        # Update lesson if lesson_id provided
        if lesson_id:
            lesson.summary = summary
            from db import db
            db.session.commit()
        
        return jsonify({
            'lesson_id': lesson_id,
            'summary': summary
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

