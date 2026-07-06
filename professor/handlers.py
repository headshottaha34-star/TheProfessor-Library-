"""
Event handlers for TheProfessor-Library
"""

from typing import Callable, List, Optional
from enum import Enum
import asyncio


class HandlerType(Enum):
    """Types of handlers"""
    MESSAGE = "message"
    CALLBACK = "callback"
    COMMAND = "command"
    INLINE_QUERY = "inline_query"


class Handler:
    """Base handler class"""
    
    def __init__(
        self,
        handler_type: HandlerType,
        callback: Callable,
        filters: Optional[List] = None,
    ):
        self.handler_type = handler_type
        self.callback = callback
        self.filters = filters or []

    async def handle(self, update: dict):
        """Execute handler with update"""
        # Apply filters
        for filter_func in self.filters:
            if not await filter_func(update):
                return False

        # Call the handler callback
        await self.callback(update)
        return True


class HandlerManager:
    """Manages all handlers for the bot"""
    
    def __init__(self):
        self.handlers: dict = {
            HandlerType.MESSAGE: [],
            HandlerType.CALLBACK: [],
            HandlerType.COMMAND: [],
            HandlerType.INLINE_QUERY: [],
        }

    def register_handler(
        self,
        handler_type: HandlerType,
        callback: Callable,
        filters: Optional[List] = None,
    ):
        """Register a new handler"""
        handler = Handler(handler_type, callback, filters)
        self.handlers[handler_type].append(handler)

    async def process_update(self, update: dict):
        """Process incoming update"""
        # Determine update type and route to appropriate handlers
        
        if "message" in update:
            await self._process_message(update["message"])
        elif "callback_query" in update:
            await self._process_callback(update["callback_query"])
        elif "inline_query" in update:
            await self._process_inline_query(update["inline_query"])

    async def _process_message(self, message: dict):
        """Process message update"""
        # Check for commands
        if "text" in message and message["text"].startswith("/"):
            for handler in self.handlers[HandlerType.COMMAND]:
                await handler.handle(message)
        
        # Process regular messages
        for handler in self.handlers[HandlerType.MESSAGE]:
            await handler.handle(message)

    async def _process_callback(self, callback_query: dict):
        """Process callback query"""
        for handler in self.handlers[HandlerType.CALLBACK]:
            await handler.handle(callback_query)

    async def _process_inline_query(self, inline_query: dict):
        """Process inline query"""
        for handler in self.handlers[HandlerType.INLINE_QUERY]:
            await handler.handle(inline_query)
