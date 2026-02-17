from flask import jsonify
from functools import wraps

def handle_errors(f):
    """Decorator for error handling"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except ValueError as e:
            return jsonify({'error': str(e), 'type': 'validation_error'}), 400
        except KeyError as e:
            return jsonify({'error': f'Missing required field: {str(e)}', 'type': 'missing_field'}), 400
        except Exception as e:
            # Log the error in production
            print(f"Error in {f.__name__}: {str(e)}")
            return jsonify({
                'error': 'An unexpected error occurred',
                'type': 'internal_error',
                'message': str(e) if __debug__ else None
            }), 500
    return decorated_function

def validate_required_fields(data, required_fields):
    """Validate that required fields are present"""
    missing = [field for field in required_fields if field not in data or not data[field]]
    if missing:
        raise ValueError(f'Missing required fields: {", ".join(missing)}')
    return True

def validate_user_role(user, allowed_roles):
    """Validate user has one of the allowed roles"""
    if user.role not in allowed_roles:
        raise ValueError(f'Access denied. Required role: {", ".join(allowed_roles)}')
    return True


