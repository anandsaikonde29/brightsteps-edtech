/**
 * Centralized error handling for frontend
 */

export const handleApiError = (error) => {
  if (error.response) {
    // Server responded with error status
    const { status, data } = error.response
    
    switch (status) {
      case 400:
        return {
          message: data.error || 'Invalid request. Please check your input.',
          type: 'validation_error'
        }
      case 401:
        return {
          message: 'Authentication required. Please login.',
          type: 'auth_error'
        }
      case 403:
        return {
          message: data.error || 'You do not have permission to perform this action.',
          type: 'permission_error'
        }
      case 404:
        return {
          message: data.error || 'Resource not found.',
          type: 'not_found'
        }
      case 500:
        return {
          message: 'Server error. Please try again later.',
          type: 'server_error'
        }
      default:
        return {
          message: data.error || 'An error occurred. Please try again.',
          type: 'unknown_error'
        }
    }
  } else if (error.request) {
    // Request made but no response
    return {
      message: 'Unable to connect to server. Please check your internet connection.',
      type: 'network_error'
    }
  } else {
    // Error in request setup
    return {
      message: error.message || 'An unexpected error occurred.',
      type: 'request_error'
    }
  }
}

export const showError = (error, context = '') => {
  const errorInfo = handleApiError(error)
  console.error(`Error ${context}:`, errorInfo)
  
  // You can integrate with a toast/notification system here
  alert(`${errorInfo.message}${context ? ` (${context})` : ''}`)
  
  return errorInfo
}

export const showSuccess = (message) => {
  // You can integrate with a toast/notification system here
  console.log('Success:', message)
  // For now, using alert - replace with toast in production
  // alert(message)
}


