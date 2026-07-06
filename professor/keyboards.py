"""
Keyboard and Button definitions for TheProfessor-Library
"""

from typing import List, Optional, Dict, Any
from dataclasses import dataclass, asdict


@dataclass
class Button:
    """Inline Button for inline keyboards"""
    text: str
    callback_data: Optional[str] = None
    url: Optional[str] = None
    switch_inline_query: Optional[str] = None
    switch_inline_query_current_chat: Optional[str] = None
    callback_game: Optional[Dict] = None
    pay: bool = False

    def to_dict(self) -> Dict[str, Any]:
        """Convert button to dictionary for API"""
        result = {"text": self.text}
        
        if self.callback_data:
            result["callback_data"] = self.callback_data
        elif self.url:
            result["url"] = self.url
        elif self.switch_inline_query is not None:
            result["switch_inline_query"] = self.switch_inline_query
        elif self.switch_inline_query_current_chat is not None:
            result["switch_inline_query_current_chat"] = self.switch_inline_query_current_chat
        elif self.callback_game:
            result["callback_game"] = self.callback_game
        elif self.pay:
            result["pay"] = True
        
        return result


@dataclass
class InlineKeyboard:
    """Inline Keyboard (buttons shown inline in message)"""
    buttons: List[List[Button]]

    def __init__(self, buttons: List[List[Button]]):
        """
        Initialize InlineKeyboard
        
        Args:
            buttons: List of button rows, each row is a list of Button objects
        """
        self.buttons = buttons

    def to_dict(self) -> Dict[str, Any]:
        """Convert keyboard to dictionary for API"""
        return {
            "inline_keyboard": [
                [button.to_dict() for button in row]
                for row in self.buttons
            ]
        }

    def add_button(self, button: Button, row: int = -1):
        """Add button to keyboard"""
        if row == -1 or row >= len(self.buttons):
            self.buttons.append([button])
        else:
            self.buttons[row].append(button)

    def add_row(self, buttons: List[Button]):
        """Add a new row of buttons"""
        self.buttons.append(buttons)


@dataclass
class ReplyKeyboard:
    """Reply Keyboard (buttons shown as keyboard)"""
    buttons: List[List[str]]
    one_time_keyboard: bool = False
    resize_keyboard: bool = False
    selective: bool = False

    def to_dict(self) -> Dict[str, Any]:
        """Convert keyboard to dictionary for API"""
        return {
            "keyboard": self.buttons,
            "one_time_keyboard": self.one_time_keyboard,
            "resize_keyboard": self.resize_keyboard,
            "selective": self.selective,
        }

    def add_button(self, text: str, row: int = -1):
        """Add button to keyboard"""
        if row == -1 or row >= len(self.buttons):
            self.buttons.append([text])
        else:
            self.buttons[row].append(text)

    def add_row(self, buttons: List[str]):
        """Add a new row of buttons"""
        self.buttons.append(buttons)


class KeyboardRemove:
    """Remove keyboard from chat"""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for API"""
        return {"remove_keyboard": True}
