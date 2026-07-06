"""
TheProfessor-Library: A powerful Python library for building Telegram bots
with inline buttons support and many advanced features.
"""

__version__ = "0.1.0"
__author__ = "TheProfessor"
__license__ = "MIT"

from .client import Client
from .types import Message, User, Chat
from .keyboards import Button, InlineKeyboard, ReplyKeyboard
from .exceptions import (
    TheProfessorError,
    AuthenticationError,
    RequestError,
)

__all__ = [
    "Client",
    "Message",
    "User",
    "Chat",
    "Button",
    "InlineKeyboard",
    "ReplyKeyboard",
    "TheProfessorError",
    "AuthenticationError",
    "RequestError",
]
