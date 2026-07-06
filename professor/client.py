"""
Main Client class for TheProfessor-Library
"""

import asyncio
import logging
from typing import Optional, Callable, Dict, Any
import aiohttp

from .handlers import HandlerManager, HandlerType
from .types import Message, CallbackQuery, User
from .exceptions import AuthenticationError, RequestError


logger = logging.getLogger(__name__)


class Client:
    """Main Telegram Bot Client"""
    
    API_URL = "https://api.telegram.org/bot"

    def __init__(self, token: str, timeout: int = 30):
        """
        Initialize Telegram bot client
        
        Args:
            token: Telegram bot token
            timeout: Request timeout in seconds
        """
        if not token:
            raise AuthenticationError("Bot token cannot be empty")
        
        self.token = token
        self.timeout = timeout
        self.session: Optional[aiohttp.ClientSession] = None
        self.handler_manager = HandlerManager()
        self.running = False
        self.last_update_id = 0

    async def _init_session(self):
        """Initialize aiohttp session"""
        if self.session is None or self.session.closed:
            self.session = aiohttp.ClientSession()

    async def close(self):
        """Close session"""
        if self.session and not self.session.closed:
            await self.session.close()

    async def _request(
        self,
        method: str,
        endpoint: str,
        **kwargs
    ) -> Dict[str, Any]:
        """Make API request"""
        await self._init_session()
        
        url = f"{self.API_URL}{self.token}/{endpoint}"
        
        try:
            async with self.session.request(
                method,
                url,
                timeout=aiohttp.ClientTimeout(total=self.timeout),
                **kwargs
            ) as response:
                data = await response.json()
                
                if not data.get("ok"):
                    raise RequestError(
                        f"API Error: {data.get('description', 'Unknown error')}"
                    )
                
                return data.get("result")
        
        except asyncio.TimeoutError:
            raise RequestError("Request timeout")
        except Exception as e:
            raise RequestError(f"Request failed: {str(e)}")

    async def get_me(self) -> User:
        """Get bot information"""
        result = await self._request("GET", "getMe")
        return User.from_dict(result)

    async def send_message(
        self,
        chat_id: int,
        text: str,
        parse_mode: str = "HTML",
        keyboard=None,
    ) -> Message:
        """Send text message"""
        payload = {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": parse_mode,
        }
        
        if keyboard:
            payload.update(keyboard.to_dict())
        
        result = await self._request(
            "POST",
            "sendMessage",
            json=payload
        )
        return Message.from_dict(result)

    async def edit_message(
        self,
        chat_id: int,
        message_id: int,
        text: str,
        parse_mode: str = "HTML",
        keyboard=None,
    ):
        """Edit message"""
        payload = {
            "chat_id": chat_id,
            "message_id": message_id,
            "text": text,
            "parse_mode": parse_mode,
        }
        
        if keyboard:
            payload.update(keyboard.to_dict())
        
        await self._request(
            "POST",
            "editMessageText",
            json=payload
        )

    async def answer_callback_query(
        self,
        callback_query_id: str,
        text: str = "",
        show_alert: bool = False,
    ):
        """Answer callback query"""
        payload = {
            "callback_query_id": callback_query_id,
            "text": text,
            "show_alert": show_alert,
        }
        
        await self._request(
            "POST",
            "answerCallbackQuery",
            json=payload
        )

    async def get_updates(self, offset: int = 0, timeout: int = 30):
        """Get updates from Telegram"""
        result = await self._request(
            "GET",
            "getUpdates",
            params={"offset": offset, "timeout": timeout}
        )
        return result or []

    async def set_webhook(self, url: str):
        """Set webhook URL"""
        await self._request(
            "POST",
            "setWebhook",
            json={"url": url}
        )

    def on_message(self, filters=None):
        """Decorator for message handler"""
        def decorator(func: Callable):
            self.handler_manager.register_handler(
                HandlerType.MESSAGE,
                func,
                filters
            )
            return func
        return decorator

    def on_callback(self, filters=None):
        """Decorator for callback query handler"""
        def decorator(func: Callable):
            self.handler_manager.register_handler(
                HandlerType.CALLBACK,
                func,
                filters
            )
            return func
        return decorator

    def on_command(self, filters=None):
        """Decorator for command handler"""
        def decorator(func: Callable):
            self.handler_manager.register_handler(
                HandlerType.COMMAND,
                func,
                filters
            )
            return func
        return decorator

    async def polling(self, poll_interval: int = 1):
        """Start polling for updates"""
        logger.info("Starting bot polling...")
        self.running = True
        
        try:
            while self.running:
                try:
                    updates = await self.get_updates(
                        offset=self.last_update_id + 1
                    )
                    
                    for update in updates:
                        self.last_update_id = update["update_id"]
                        await self.handler_manager.process_update(update)
                    
                    if not updates:
                        await asyncio.sleep(poll_interval)
                
                except RequestError as e:
                    logger.error(f"Request error: {e}")
                    await asyncio.sleep(poll_interval * 2)
        
        except asyncio.CancelledError:
            logger.info("Polling cancelled")
        finally:
            await self.close()

    def run(self, poll_interval: int = 1):
        """Run bot with polling"""
        try:
            asyncio.run(self.polling(poll_interval))
        except KeyboardInterrupt:
            logger.info("Bot stopped")
            self.running = False

    async def stop(self):
        """Stop bot"""
        self.running = False
        await self.close()
