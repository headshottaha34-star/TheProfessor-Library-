"""
Type definitions for TheProfessor-Library
"""

from typing import Optional, List, Dict, Any
from dataclasses import dataclass


@dataclass
class User:
    """Telegram User information"""
    id: int
    is_bot: bool
    first_name: str
    last_name: Optional[str] = None
    username: Optional[str] = None
    language_code: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "User":
        """Create User from dictionary"""
        return cls(
            id=data["id"],
            is_bot=data.get("is_bot", False),
            first_name=data.get("first_name", ""),
            last_name=data.get("last_name"),
            username=data.get("username"),
            language_code=data.get("language_code"),
        )


@dataclass
class Chat:
    """Telegram Chat information"""
    id: int
    type: str
    title: Optional[str] = None
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Chat":
        """Create Chat from dictionary"""
        return cls(
            id=data["id"],
            type=data.get("type", "private"),
            title=data.get("title"),
            username=data.get("username"),
            first_name=data.get("first_name"),
            last_name=data.get("last_name"),
        )


@dataclass
class Message:
    """Telegram Message"""
    message_id: int
    date: int
    chat: Chat
    from_user: User
    text: Optional[str] = None
    photo: Optional[List[Dict]] = None
    video: Optional[Dict] = None
    document: Optional[Dict] = None
    reply_to_message: Optional["Message"] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Message":
        """Create Message from dictionary"""
        return cls(
            message_id=data["message_id"],
            date=data["date"],
            chat=Chat.from_dict(data["chat"]),
            from_user=User.from_dict(data["from"]),
            text=data.get("text"),
            photo=data.get("photo"),
            video=data.get("video"),
            document=data.get("document"),
            reply_to_message=None,  # TODO: Handle nested messages
        )

    async def reply(self, text: str, keyboard=None, parse_mode: str = "HTML"):
        """Reply to this message"""
        # TODO: Implement reply logic
        pass

    async def edit(self, text: str, parse_mode: str = "HTML"):
        """Edit this message"""
        # TODO: Implement edit logic
        pass

    async def delete(self):
        """Delete this message"""
        # TODO: Implement delete logic
        pass


@dataclass
class CallbackQuery:
    """Telegram Callback Query (Button press)"""
    id: str
    from_user: User
    chat_instance: str
    message: Optional[Message] = None
    data: Optional[str] = None
    inline_message_id: Optional[str] = None

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CallbackQuery":
        """Create CallbackQuery from dictionary"""
        message_data = data.get("message")
        message = Message.from_dict(message_data) if message_data else None

        return cls(
            id=data["id"],
            from_user=User.from_dict(data["from"]),
            chat_instance=data["chat_instance"],
            message=message,
            data=data.get("data"),
            inline_message_id=data.get("inline_message_id"),
        )

    async def answer(self, text: str = "", show_alert: bool = False):
        """Answer callback query with notification"""
        # TODO: Implement answer logic
        pass

    async def edit_message(self, text: str, keyboard=None):
        """Edit message associated with this callback"""
        # TODO: Implement edit logic
        pass
