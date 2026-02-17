import re
from datetime import datetime

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        raise ValueError('Invalid email format')
    return True

def validate_password(password):
    """Validate password strength"""
    if len(password) < 6:
        raise ValueError('Password must be at least 6 characters long')
    return True

def validate_grade_level(grade_level):
    """Validate grade level"""
    if grade_level is not None and (grade_level < 1 or grade_level > 12):
        raise ValueError('Grade level must be between 1 and 12')
    return True

def validate_role(role):
    """Validate user role"""
    allowed_roles = ['student', 'teacher', 'parent']
    if role not in allowed_roles:
        raise ValueError(f'Role must be one of: {", ".join(allowed_roles)}')
    return True

def validate_date(date_string):
    """Validate date string format"""
    try:
        datetime.fromisoformat(date_string.replace('Z', '+00:00'))
        return True
    except (ValueError, AttributeError):
        raise ValueError('Invalid date format. Use ISO format (YYYY-MM-DDTHH:MM:SS)')


