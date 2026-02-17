"""
Database seeding script for BrightSteps
Creates sample data for students, teachers, quizzes, and lessons
"""
from app import app, db
from models.user import User
from models.quiz import Quiz, Question, Option
from models.performance import QuizAttempt, Answer
from models.lesson import Lesson
from models.learning_path import LearningPath, LearningPathItem
import bcrypt
from datetime import datetime, timedelta
import random

def create_users():
    """Create sample users"""
    print("Creating users...")
    
    # Create teachers
    teachers = [
        {'username': 'teacher1', 'email': 'teacher1@brightsteps.com', 'role': 'teacher'},
        {'username': 'teacher2', 'email': 'teacher2@brightsteps.com', 'role': 'teacher'},
    ]
    
    for teacher_data in teachers:
        if not User.query.filter_by(username=teacher_data['username']).first():
            password_hash = bcrypt.hashpw('password123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            teacher = User(
                username=teacher_data['username'],
                email=teacher_data['email'],
                password_hash=password_hash,
                role=teacher_data['role']
            )
            db.session.add(teacher)
    
    # Create students
    students = [
        {'username': 'student1', 'email': 'student1@brightsteps.com', 'role': 'student', 'grade_level': 5},
        {'username': 'student2', 'email': 'student2@brightsteps.com', 'role': 'student', 'grade_level': 5},
        {'username': 'student3', 'email': 'student3@brightsteps.com', 'role': 'student', 'grade_level': 6},
        {'username': 'student4', 'email': 'student4@brightsteps.com', 'role': 'student', 'grade_level': 6},
        {'username': 'student5', 'email': 'student5@brightsteps.com', 'role': 'student', 'grade_level': 7},
    ]
    
    for student_data in students:
        if not User.query.filter_by(username=student_data['username']).first():
            password_hash = bcrypt.hashpw('password123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            student = User(
                username=student_data['username'],
                email=student_data['email'],
                password_hash=password_hash,
                role=student_data['role'],
                grade_level=student_data['grade_level']
            )
            db.session.add(student)
    
    # Create parent
    if not User.query.filter_by(username='parent1').first():
        password_hash = bcrypt.hashpw('password123'.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        parent = User(
            username='parent1',
            email='parent1@brightsteps.com',
            password_hash=password_hash,
            role='parent'
        )
        db.session.add(parent)
    
    db.session.commit()
    print("Users created!")

def create_quizzes():
    """Create sample quizzes"""
    print("Creating quizzes...")
    
    teacher = User.query.filter_by(role='teacher').first()
    if not teacher:
        print("No teacher found. Please create users first.")
        return
    
    quizzes_data = [
        {
            'title': 'Math Basics - Addition and Subtraction',
            'description': 'Test your understanding of basic addition and subtraction',
            'subject': 'Math',
            'grade_level': 5,
            'questions': [
                {
                    'text': 'What is 15 + 27?',
                    'options': ['40', '42', '41', '43'],
                    'correct': 1
                },
                {
                    'text': 'What is 50 - 23?',
                    'options': ['27', '26', '28', '25'],
                    'correct': 0
                },
                {
                    'text': 'What is 12 + 18?',
                    'options': ['28', '30', '29', '31'],
                    'correct': 1
                }
            ]
        },
        {
            'title': 'Science - Plant Life Cycle',
            'description': 'Learn about how plants grow and reproduce',
            'subject': 'Science',
            'grade_level': 5,
            'questions': [
                {
                    'text': 'What do plants need to grow?',
                    'options': ['Water only', 'Sunlight only', 'Water, sunlight, and soil', 'Soil only'],
                    'correct': 2
                },
                {
                    'text': 'What is the first stage of a plant life cycle?',
                    'options': ['Seed', 'Sprout', 'Flower', 'Fruit'],
                    'correct': 0
                }
            ]
        },
        {
            'title': 'English - Grammar Basics',
            'description': 'Test your grammar knowledge',
            'subject': 'English',
            'grade_level': 6,
            'questions': [
                {
                    'text': 'Which sentence is correct?',
                    'options': [
                        'I am going to the store.',
                        'I is going to the store.',
                        'I are going to the store.',
                        'I be going to the store.'
                    ],
                    'correct': 0
                },
                {
                    'text': 'What is a noun?',
                    'options': [
                        'An action word',
                        'A person, place, or thing',
                        'A describing word',
                        'A connecting word'
                    ],
                    'correct': 1
                }
            ]
        },
        {
            'title': 'History - Ancient Civilizations',
            'description': 'Learn about ancient civilizations',
            'subject': 'History',
            'grade_level': 6,
            'questions': [
                {
                    'text': 'Which ancient civilization built the pyramids?',
                    'options': ['Romans', 'Greeks', 'Egyptians', 'Mayans'],
                    'correct': 2
                },
                {
                    'text': 'What was the main writing system of ancient Egypt?',
                    'options': ['Alphabet', 'Hieroglyphics', 'Cuneiform', 'Latin'],
                    'correct': 1
                }
            ]
        }
    ]
    
    for quiz_data in quizzes_data:
        if not Quiz.query.filter_by(title=quiz_data['title']).first():
            quiz = Quiz(
                title=quiz_data['title'],
                description=quiz_data['description'],
                subject=quiz_data['subject'],
                grade_level=quiz_data['grade_level'],
                created_by=teacher.id,
                time_limit=30
            )
            db.session.add(quiz)
            db.session.flush()
            
            for idx, q_data in enumerate(quiz_data['questions']):
                question = Question(
                    quiz_id=quiz.id,
                    question_text=q_data['text'],
                    question_type='multiple_choice',
                    points=1,
                    order=idx
                )
                db.session.add(question)
                db.session.flush()
                
                for opt_idx, opt_text in enumerate(q_data['options']):
                    option = Option(
                        question_id=question.id,
                        option_text=opt_text,
                        is_correct=(opt_idx == q_data['correct']),
                        order=opt_idx
                    )
                    db.session.add(option)
    
    db.session.commit()
    print("Quizzes created!")

def create_lessons():
    """Create sample lessons"""
    print("Creating lessons...")
    
    lessons_data = [
        {
            'title': 'Introduction to Fractions',
            'content': 'Fractions represent parts of a whole. A fraction has two parts: the numerator (top number) and the denominator (bottom number). For example, 1/2 means one part out of two equal parts.',
            'subject': 'Math',
            'grade_level': 5,
            'order': 1
        },
        {
            'title': 'Photosynthesis Explained',
            'content': 'Photosynthesis is the process by which plants make their own food using sunlight, water, and carbon dioxide. This process produces oxygen that we breathe.',
            'subject': 'Science',
            'grade_level': 5,
            'order': 1
        },
        {
            'title': 'Parts of Speech',
            'content': 'There are eight main parts of speech: nouns, verbs, adjectives, adverbs, pronouns, prepositions, conjunctions, and interjections. Each has a specific role in a sentence.',
            'subject': 'English',
            'grade_level': 6,
            'order': 1
        }
    ]
    
    for lesson_data in lessons_data:
        if not Lesson.query.filter_by(title=lesson_data['title']).first():
            lesson = Lesson(
                title=lesson_data['title'],
                content=lesson_data['content'],
                subject=lesson_data['subject'],
                grade_level=lesson_data['grade_level'],
                order=lesson_data['order']
            )
            db.session.add(lesson)
    
    db.session.commit()
    print("Lessons created!")

def create_quiz_attempts():
    """Create sample quiz attempts"""
    print("Creating quiz attempts...")
    
    students = User.query.filter_by(role='student').all()
    quizzes = Quiz.query.all()
    
    if not students or not quizzes:
        print("No students or quizzes found.")
        return
    
    for student in students:
        # Each student attempts 2-3 quizzes
        selected_quizzes = random.sample(quizzes, min(3, len(quizzes)))
        
        for quiz in selected_quizzes:
            if quiz.grade_level == student.grade_level or abs(quiz.grade_level - student.grade_level) <= 1:
                # Create attempt
                started_at = datetime.utcnow() - timedelta(days=random.randint(1, 30))
                attempt = QuizAttempt(
                    user_id=student.id,
                    quiz_id=quiz.id,
                    started_at=started_at
                )
                db.session.add(attempt)
                db.session.flush()
                
                # Answer questions
                total_points = 0
                earned_points = 0
                
                for question in quiz.questions:
                    total_points += question.points
                    
                    # Randomly answer (70% chance of correct answer)
                    is_correct = random.random() < 0.7
                    selected_option = None
                    
                    if is_correct:
                        # Select correct option
                        correct_option = Option.query.filter_by(
                            question_id=question.id,
                            is_correct=True
                        ).first()
                        selected_option = correct_option
                        earned_points += question.points
                    else:
                        # Select random incorrect option
                        options = Option.query.filter_by(question_id=question.id).all()
                        incorrect_options = [opt for opt in options if not opt.is_correct]
                        if incorrect_options:
                            selected_option = random.choice(incorrect_options)
                    
                    answer = Answer(
                        attempt_id=attempt.id,
                        question_id=question.id,
                        selected_option_id=selected_option.id if selected_option else None,
                        is_correct=is_correct,
                        points_earned=question.points if is_correct else 0
                    )
                    db.session.add(answer)
                
                # Complete attempt
                completed_at = started_at + timedelta(minutes=random.randint(10, 25))
                attempt.completed_at = completed_at
                attempt.score = earned_points
                attempt.total_points = total_points
                attempt.time_taken = int((completed_at - started_at).total_seconds())
    
    db.session.commit()
    print("Quiz attempts created!")

def main():
    """Main seeding function"""
    with app.app_context():
        print("Starting database seeding...")
        print("=" * 50)
        
        # Drop and recreate tables (use with caution in production!)
        # db.drop_all()
        # db.create_all()
        
        create_users()
        create_quizzes()
        create_lessons()
        create_quiz_attempts()
        
        print("=" * 50)
        print("Database seeding completed!")
        print("\nSample login credentials:")
        print("Teacher: teacher1 / password123")
        print("Student: student1 / password123")
        print("Parent: parent1 / password123")

if __name__ == '__main__':
    main()


