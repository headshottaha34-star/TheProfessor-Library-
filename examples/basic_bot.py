"""
Basic example of using TheProfessor-Library
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from professor import Client, Button, InlineKeyboard
import os
from dotenv import load_dotenv

# Load token from environment
load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    print("Please set TELEGRAM_BOT_TOKEN environment variable")
    exit(1)

# Create bot client
bot = Client(token=TOKEN)


@bot.on_message()
async def handle_message(update):
    """Handle incoming messages"""
    message = update
    chat_id = message["chat"]["id"]
    text = message.get("text", "")
    
    if text == "/start":
        # Create inline buttons
        buttons = [
            [
                Button("🔘 گزینه 1", callback_data="btn1"),
                Button("🔘 گزینه 2", callback_data="btn2"),
            ],
            [Button("📱 وبسایت", url="https://example.com")],
        ]
        keyboard = InlineKeyboard(buttons)
        
        await bot.send_message(
            chat_id=chat_id,
            text="<b>سلام! 👋</b>\n\nیک گزینه را انتخاب کنید:",
            keyboard=keyboard,
        )
    else:
        # Echo message
        await bot.send_message(
            chat_id=chat_id,
            text=f"شما نوشتید: <b>{text}</b>",
        )


@bot.on_callback()
async def handle_callback(update):
    """Handle button clicks"""
    callback_query = update
    callback_id = callback_query["id"]
    data = callback_query.get("data")
    message = callback_query.get("message")
    
    # Answer callback query (notification)
    await bot.answer_callback_query(
        callback_query_id=callback_id,
        text=f"شما روی {data} کلیک کردید! ✅",
        show_alert=False,
    )
    
    # Edit message
    if message:
        chat_id = message["chat"]["id"]
        message_id = message["message_id"]
        
        # Create new buttons
        buttons = [
            [Button("↩️ بازگشت", callback_data="back")],
        ]
        keyboard = InlineKeyboard(buttons)
        
        await bot.edit_message(
            chat_id=chat_id,
            message_id=message_id,
            text=f"<b>شما گزینه {data} را انتخاب کردید!</b>",
            keyboard=keyboard,
        )


if __name__ == "__main__":
    try:
        print("🚀 ربات شروع شد...")
        print("برای توقف ربات Ctrl+C را فشار دهید")
        bot.run()
    except KeyboardInterrupt:
        print("\n❌ ربات متوقف شد")
