import os
import sys
import subprocess

# ========= AUTO INSTALL =========
def install(pkg):
    subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])

try:
    import telebot
    from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
except ImportError:
    install("pyTelegramBotAPI")
    import telebot
    from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ========= CONFIG =========
BOT_TOKEN = "8575850922:AAFPp_al_n_b4IQkeC8xWIIepPHNnJW45Gc"      # REAL token
ADMIN_ID = 6437994839              # REAL telegram ID (number)

bot = telebot.TeleBot(BOT_TOKEN)

# ========= BUTTONS =========
def buttons():
    kb = InlineKeyboardMarkup()
    kb.add(
        InlineKeyboardButton("💻 Terminal Mode", callback_data="terminal"),
        InlineKeyboardButton("⛔ Stop All Python", callback_data="stop_all")
    )
    return kb

# ========= START =========
@bot.message_handler(commands=["start"])
def start(msg):
    if msg.from_user.id != ADMIN_ID:
        return
    bot.send_message(
        msg.chat.id,
        "🖥 Terminal Bot ON ✅\n\n"
        "👉 Ab jo bhi message bhejoge\n"
        "👉 Wo terminal command ban jayega\n\n"
        "Example:\n"
        "`ls`\n"
        "`python test.py`\n"
        "`pip install requests`",
        reply_markup=buttons(),
        parse_mode="Markdown"
    )

# ========= BUTTON HANDLER =========
@bot.callback_query_handler(func=lambda c: True)
def callbacks(call):
    if call.from_user.id != ADMIN_ID:
        return

    if call.data == "stop_all":
        os.system("pkill -f python")
        bot.send_message(call.message.chat.id, "⛔ All python processes stopped")

    elif call.data == "terminal":
        bot.send_message(
            call.message.chat.id,
            "💻 Terminal mode active\n"
            "Ab direct command bhejo"
        )

# ========= TERMINAL (MAIN FIX) =========
@bot.message_handler(func=lambda m: True)
def terminal(msg):
    if msg.from_user.id != ADMIN_ID:
        return

    if msg.text.startswith("/"):
        return  # ignore commands

    try:
        output = subprocess.check_output(
            msg.text,
            shell=True,
            stderr=subprocess.STDOUT,
            timeout=60
        ).decode()

        if not output.strip():
            output = "✅ Command executed"

        if len(output) > 4000:
            output = output[:4000]

        bot.reply_to(msg, f"```{output}```", parse_mode="Markdown")

    except Exception as e:
        bot.reply_to(msg, f"❌ Error:\n{e}")

# ========= RUN =========
print("Bot running...")
bot.infinity_polling(skip_pending=True)
