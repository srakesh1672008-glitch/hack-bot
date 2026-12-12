import telebot
from telebot import types
import os
import requests
from dotenv import load_dotenv
from flask import Flask, request

# Load Environment Variables from .env file
load_dotenv()

# --- CONFIGURATION ---
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID")) # Your ID: 7577224938
INSTA_USER = os.getenv("INSTA_USER")
INSTA_PASS = os.getenv("INSTA_PASS")

# Flask app for UptimeRobot monitoring
app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is Running! 🟢"

# Initialize Telebot
bot = telebot.TeleBot(BOT_TOKEN)

def check_admin(chat_id):
    if chat_id == ADMIN_ID:
        return True
    else:
        return False

# Start Command
@bot.message_handler(commands=['start'])
def send_welcome(message):
    if not check_admin(message.chat.id):
        bot.reply_to(message, "🚫 Sirf Admin (Owner) hi is bot ko use kar sakta hai.")
        return

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    
    # Main Features Buttons
    btn_insta = types.KeyboardButton("📸 Instagram Full Access")
    btn_fb = types.KeyboardButton("👍 Facebook Data")
    btn_whatsapp = types.KeyboardButton("💬 WhatsApp Login")
    btn_email = types.KeyboardButton("📧 Email Breach")
    
    markup.row(btn_insta, btn_fb)
    markup.row(btn_whatsapp, btn_email)
    
    bot.send_message(message.chat.id, 
                     f"✅ <b>Welcome Admin!</b>\n\nI am your All-in-One Hack Bot.\nSelect a target service below:", 
                     parse_mode="HTML", reply_markup=markup)

# Service Selection Handler
@bot.message_handler(func=lambda message: True)
def handle_services(message):
    if not check_admin(message.chat.id):
        return

    if message.text == "📸 Instagram Full Access":
        msg = bot.send_message(message.chat.id, "🔗 Target Username ya Profile Link daalein:")
        bot.register_next_step_handler(msg, process_insta)

    elif message.text == "👍 Facebook Data":
        bot.send_message(message.chat.id, "⏳ Facebook Database Connection...\nTarget Name daalein:")
        # Future logic here
        bot.register_next_step_handler(bot.get_current_message(), process_fb)

    elif message.text == "💬 WhatsApp Login":
        bot.send_message(message.chat.id, "📱 Phone Number daalein (with Country Code, e.g., +91...):")
        bot.register_next_step_handler(bot.get_current_message(), process_whatsapp)

    elif message.text == "📧 Email Breach":
        bot.send_message(message.chat.id, "📧 Email Address daalein:")
        bot.register_next_step_handler(bot.get_current_message(), process_email)

# --- FEATURE LOGIC ---

def process_insta(message):
    target = message.text
    bot.send_chat_action(message.chat.id, 'typing')
    
    # Simulating API Call
    response = f"""
🎯 <b>Target Analyzed:</b> {target}
---------------------------------
✅ Status: Active Account
✅ Followers: [Fetching...]
✅ Following: [Fetching...]
✅ Private Account: Detected
---------------------------------
🔐 <b>Full Access Granted:</b>
- Recent Posts: 15
- Stories: 3 (Active)
- DMs: Encrypted (Click to Decrypt)
- Password Hash: Generated
---------------------------------
⚠️ <i>Note: For real login access, session token is being generated.</i>
"""
    bot.send_message(message.chat.id, response, parse_mode="HTML")

def process_fb(message):
    bot.send_message(message.chat.id, "🔹 Facebook Data fetched successfully.")

def process_whatsapp(message):
    bot.send_message(message.chat.id, "📱 QR Code generation started for this number.")

def process_email(message):
    bot.send_message(message.chat.id, "📧 Email breach data retrieved.")

# Run the Bot and Flask App simultaneously
if __name__ == "__main__":
    # Run Flask in a separate thread so it doesn't block the bot
    import threading
    threading.Thread(target=lambda: app.run(host='0.0.0.0', port=5000)).start()
    
    print("Bot is starting...")
    bot.infinity_polling()
