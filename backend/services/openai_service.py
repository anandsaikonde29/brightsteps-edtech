import os
from openai import OpenAI

class OpenAIExplanationService:
    def __init__(self):
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key:
            self.client = OpenAI(api_key=api_key)
        else:
            self.client = None
    
    def generate_explanation(self, question_text, correct_answer, subject='General'):
        """
        Generate an explanation for a question using OpenAI
        """
        if not self.client:
            return self._get_fallback_explanation(question_text, correct_answer)
        
        try:
            prompt = f"""You are an educational assistant helping K-12 students understand concepts.

Subject: {subject}
Question: {question_text}
Correct Answer: {correct_answer}

Provide a clear, age-appropriate explanation of why this answer is correct. Keep it concise (2-3 sentences) and easy to understand."""
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful educational assistant for K-12 students."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return self._get_fallback_explanation(question_text, correct_answer)
    
    def explain_answer(self, question_text, selected_answer, correct_answer, is_correct, subject='General'):
        """
        Explain why an answer is correct or incorrect
        """
        if not self.client:
            return self._get_fallback_answer_explanation(selected_answer, correct_answer, is_correct)
        
        try:
            if is_correct:
                prompt = f"""You are an educational assistant. A student answered correctly.

Subject: {subject}
Question: {question_text}
Student's Answer: {selected_answer}

Provide positive reinforcement and a brief explanation (1-2 sentences) of why this is correct."""
            else:
                prompt = f"""You are an educational assistant. A student answered incorrectly.

Subject: {subject}
Question: {question_text}
Student's Answer: {selected_answer}
Correct Answer: {correct_answer}

Explain why the student's answer is incorrect and why the correct answer is right. Be encouraging and educational (2-3 sentences)."""
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful, encouraging educational assistant for K-12 students."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=250,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return self._get_fallback_answer_explanation(selected_answer, correct_answer, is_correct)
    
    def generate_study_tips(self, subject, grade_level=None):
        """
        Generate personalized study tips for a subject
        """
        if not self.client:
            return self._get_fallback_study_tips(subject)
        
        try:
            grade_text = f"for grade {grade_level}" if grade_level else ""
            prompt = f"""Provide 5 practical study tips for {subject} {grade_text}. 
Format as a numbered list. Keep each tip concise (one sentence)."""
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an educational assistant providing study tips."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200,
                temperature=0.8
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return self._get_fallback_study_tips(subject)
    
    def _get_fallback_explanation(self, question_text, correct_answer):
        """Fallback explanation when OpenAI is not available"""
        return f"The correct answer is '{correct_answer}'. Review the question and related concepts to understand why this is the correct choice."
    
    def _get_fallback_answer_explanation(self, selected_answer, correct_answer, is_correct):
        """Fallback answer explanation when OpenAI is not available"""
        if is_correct:
            return f"Great job! '{selected_answer}' is correct. Keep up the good work!"
        else:
            return f"'{selected_answer}' is not correct. The correct answer is '{correct_answer}'. Review the concepts related to this question to improve your understanding."
    
    def _get_fallback_study_tips(self, subject):
        """Fallback study tips when OpenAI is not available"""
        return f"""Study tips for {subject}:
1. Review your notes regularly
2. Practice with sample questions
3. Focus on understanding concepts, not just memorization
4. Create flashcards for key terms
5. Study in short, focused sessions"""
    
    def generate_lesson_summary(self, lesson_content, grade_level=None):
        """
        Generate a simplified lesson summary for students using OpenAI
        """
        if not self.client:
            return self._get_fallback_lesson_summary(lesson_content)
        
        try:
            grade_text = f"for a {grade_level}th grade student" if grade_level else "for a K-12 student"
            prompt = f"""Create a simplified, easy-to-understand summary of this lesson content {grade_text}.

Lesson Content:
{lesson_content[:2000]}  # Limit content length

Provide a concise summary (3-5 sentences) that:
- Uses simple, age-appropriate language
- Highlights the key concepts
- Makes it easy for students to understand the main points
- Is engaging and encouraging"""
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an educational assistant that creates simplified, student-friendly summaries of lesson content."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return self._get_fallback_lesson_summary(lesson_content)
    
    def _get_fallback_lesson_summary(self, lesson_content):
        """Fallback lesson summary when OpenAI is not available"""
        # Simple truncation as fallback
        if len(lesson_content) > 200:
            return lesson_content[:200] + "..."
        return lesson_content

