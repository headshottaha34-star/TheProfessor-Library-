"""
Exception classes for TheProfessor-Library
"""


class TheProfessorError(Exception):
    """Base exception class for TheProfessor-Library"""
    pass


class AuthenticationError(TheProfessorError):
    """Raised when authentication fails"""
    pass


class RequestError(TheProfessorError):
    """Raised when API request fails"""
    pass


class ValidationError(TheProfessorError):
    """Raised when validation fails"""
    pass


class NotFoundError(TheProfessorError):
    """Raised when resource is not found"""
    pass


class TimeoutError(TheProfessorError):
    """Raised when request times out"""
    pass
