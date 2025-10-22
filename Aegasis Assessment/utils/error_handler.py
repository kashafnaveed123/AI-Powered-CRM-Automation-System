import traceback
from utils.logger import get_logger

logger = get_logger(__name__)

def handle_error(exception, context=""):
    """
    Centralized error handling function
    
    Args:
        exception: The exception that occurred
        context (str): Context where error occurred (e.g., 'HubSpotAgent')
    
    Returns:
        dict: Standardized error response
    """
    error_message = f"Error in {context}: {str(exception)}" if context else str(exception)
    
    # Log the error
    logger.error(error_message)
    logger.debug(traceback.format_exc())
    
    # Return standardized error response
    return {
        "status": "error",
        "message": error_message,
        "context": context,
        "type": type(exception).__name__
    }