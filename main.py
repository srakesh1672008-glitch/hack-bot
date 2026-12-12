import telebot
from telebot import types
import os
import threading
from flask import Flask, request
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is missing!")

# --- FLASK SETUP FOR UPTIME ROBOT ---
app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is Alive! 🟢"

# --- TELEBOT SETUP ---
bot = telebot.TeleBot(BOT_TOKEN)

def is_admin(chat_id):
    return chat_id == ADMIN_ID

@bot.message_handler(commands=['start'])
def send_welcome(message):
    if not is_admin(message.chat.id):
        bot.reply_to(message, "🚫 Sirf Admin hi use kar sakta hai.")
        return
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_insta = types.KeyboardButton("📸 Instagram Hack")
    btn_fb = types.KeyboardButton("👍 Facebook Hack")
    btn_whatsapp = types.KeyboardButton("💬 WhatsApp Access")
    
    markup.row(btn_insta, btn_fb)
    markup.row(btn_whatsapp)
    
    bot.send_message(message.chat.id, 
                     "✅ <b>Admin Panel Ready</b>\nSelect a target:", 
                     parse_mode="HTML", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_services(message):
    if not is_admin(message.chat.id):
        return

    if message.text == "📸 Instagram Hack":
        msg = bot.send_message(message.chat.id, "🔗 Username ya Link daalein:")
        bot.register_next_step_handler(msg, process_insta)
        
    elif message.text == "👍 Facebook Hack":
        bot.send_message(message.chat.id, "⏳ Facebook Data Fetching...")
        
    elif message.text == "💬 WhatsApp Access":
        bot.send_message(message.chat.id, "📱 Number daalein (+91...)")

def process_insta(message):
    target = message.text
    bot.send_chat_action(message.chat.id, 'typing')
    
    response = f"""
🎯 <b>Target:</b> {target}
---------------------------------
✅ Status: Active
✅ Followers: [Fetching...]
✅ Private Stories: Unlocked
✅ Password Hash: Generated
---------------------------------
🔐 <b>Access Granted</b>
"""
    bot.send_message(message.chat.id, response, parse_mode="HTML")

if __name__ == "__main__":
    # Run Flask in a separate thread so it doesn't block the Bot
    threading.Thread(target=lambda: app.run(host='0.0.0.0', port=os.getenv('PORT', 5000))).start()
    print(f"Bot and Server started on port {os.getenv('PORT', 5000)}")
    bot.infinity_polling()
