"""Postie exceptions"""


class PostieError(Exception):
    """Base exception for Postie"""
    pass


class PostieAPIError(PostieError):
    """Raised when Postmark API returns an error"""
    
    def __init__(self, message, error_code=None, status_code=None):
        super().__init__(message)
        self.error_code = error_code
        self.status_code = status_code
