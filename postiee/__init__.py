"""Postie - A minimal Python client for Postmark API"""

from .client import PostieClient
from .exceptions import PostieError, PostieAPIError

__version__ = "0.1.1"
__all__ = ["PostieClient", "PostieError", "PostieAPIError"]

# Django backend is imported separately to avoid Django dependency
# from postiee.django_backend import PostieEmailBackend
