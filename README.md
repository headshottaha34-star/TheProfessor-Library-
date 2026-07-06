# TheProfessor-Library 📚

یک کتابخانه Python قدرتمند برای ساخت ربات‌های Telegram با پشتیبانی کامل از دکمه‌های شیشه‌ای و بسیاری از ویژگی‌های پیشرفته.

## ویژگی‌ها ✨

- 🤖 اتصال آسان به Telegram Bot API
- 🔘 پشتیبانی کامل از دکمه‌های شیشه‌ای (Inline Buttons)
- ⌨️ پشتیبانی از دکمه‌های معمولی (Reply Keyboard)
- 📨 ارسال و دریافت پیام‌های متنی، عکس، فیلم و فایل‌ها
- 🎯 سیستم handlers برای مدیریت رویدادها
- ⚡ پشتیبانی Async/Await
- 🔐 امنیت و validation پیام‌ها

## نصب 📦

```bash
pip install TheProfessor-Library
```

## استفاده سریع 🚀

```python
from professor import Client, Button, InlineKeyboard

# ایجاد کلاینت
bot = Client(token="YOUR_BOT_TOKEN")

# تعریف handler
@bot.on_message()
async def handle_message(message):
    # ایجاد دکمه‌های شیشه‌ای
    buttons = [
        [Button("گزینه 1", callback_data="opt1")],
        [Button("گزینه 2", callback_data="opt2")]
    ]
    keyboard = InlineKeyboard(buttons)
    
    await message.reply("سلام! یک گزینه را انتخاب کنید:", keyboard=keyboard)

# اجرای ربات
bot.run()
```

## مستندات 📖

برای مطالعه مستندات کامل [اینجا](https://github.com/headshottaha34-star/TheProfessor-Library-/wiki) را ببینید.

## مثال‌ها 💡

بیشتر مثال‌ها در پوشه `examples/` موجود است.

## لایسنس 📄

MIT License

## نویسنده ✍️

**TheProfessor** - headshottaha34-star
