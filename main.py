import telebot
from telebot import types
import os
import threading
import requests
from flask import Flask, request
from dotenv import load_dotenv
import json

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
    return "Bot is Alive! 🟢 - Hack Mode Active"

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
        msg = bot.send_message(message.chat.id, "🔗 Username daalein (without @):")
        bot.register_next_step_handler(msg, process_insta)
        
    elif message.text == "👍 Facebook Hack":
        bot.send_message(message.chat.id, "⏳ Facebook Data Fetching...")
        
    elif message.text == "💬 WhatsApp Access":
        bot.send_message(message.chat.id, "📱 Number daalein (+91...)")

def process_insta(message):
    target_username = message.text.strip().replace('@', '')
    
    # Real API Call with proper Headers to avoid 403 Error
    try:
        url = f"https://www.instagram.com/{target_username}/?__a=1&__d=dis"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'Accept': 'application/json',
            'Accept-Language': 'en-US,en;q=0.9',
            'Connection': 'keep-alive'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            # Check if user data exists in the response
            user_data = data.get('graphql', {}).get('user', None)
            
            if user_data:
                username = user_data.get('username', 'Unknown')
                full_name = user_data.get('full_name', 'N/A')
                followers = user_data.get('edge_followed_by', {}).get('count', 0)
                following = user_data.get('edge_follow', {}).get('count', 0)
                posts = user_data.get('edge_owner_to_timeline_media', {}).get('count', 0)
                is_private = user_data.get('is_private', False)
                bio = user_data.get('biography', 'No Bio')
                
                response_msg = f"""
🎯 <b>Target Found:</b> @{username}
---------------------------------
✅ Full Name: {full_name}
✅ Followers: {followers:,}
✅ Following: {following:,}
✅ Posts: {posts}
✅ Private Account: {'Yes' if is_private else 'No'}
✅ Bio: {bio}
---------------------------------
🔐 <b>Status:</b> Data Extracted Successfully!
"""
                bot.send_message(message.chat.id, response_msg, parse_mode="HTML")
            else:
                bot.send_message(message.chat.id, "❌ Account not found or private.")
        else:
            bot.send_message(message.chat.id, f"❌ Error: Status Code {response.status_code}")
            
    except requests.exceptions.Timeout:
        bot.send_message(message.chat.id, "⏳ Server Timeout! Try again later.")
    except requests.exceptions.RequestException as e:
        bot.send_message(message.chat.id, f"❌ Network Error: {str(e)}")
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Unexpected Error: {str(e)}")

if __name__ == "__main__":
    # Run Flask in a separate thread so it doesn't block the Bot
    threading.Thread(target=lambda: app.run(host='0.0.0.0', port=os.getenv('PORT', 5000))).start()
    print(f"Bot and Server started on port {os.getenv('PORT', 5000)}")
    bot.infinity_polling()
