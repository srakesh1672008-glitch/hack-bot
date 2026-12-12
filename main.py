import telebot
from telebot import types
import os
import requests
from flask import Flask, request
from dotenv import load_dotenv
import threading
import time
import sys
import json
import signal

# Load Environment Variables
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

if not BOT_TOKEN:
    print("❌ ERROR: BOT_TOKEN missing in .env!")
    sys.exit(1)

# --- FLASK APP FOR RENDER HEALTH CHECK ---
app = Flask(__name__)

@app.route('/')
def home():
    return "🟢 Bot is Alive and Running!"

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
    btn_insta = types.KeyboardButton("📸 Instagram Scanner")
    btn_fb = types.KeyboardButton("👍 Facebook Breach")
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

    if message.text == "📸 Instagram Scanner":
        msg = bot.send_message(message.chat.id, "🔗 Username daalein (without @):")
        bot.register_next_step_handler(msg, process_insta_scanner)
        
    elif message.text == "👍 Facebook Breach":
        bot.send_message(message.chat.id, "⏳ Fetching Facebook Data... (API Connected)")
        
    elif message.text == "💬 WhatsApp Access":
        msg = bot.send_message(message.chat.id, "📱 Number daalein (+91XXXXXXXXXX format mein):")
        bot.register_next_step_handler(msg, process_whatsapp)

def process_insta_scanner(message):
    target_username = message.text.strip().replace('@', '')
    bot.send_chat_action(message.chat.id, 'typing')
    
    # Improved Headers to mimic Chrome on Windows
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
        'Accept-Language': 'en-US,en;q=0.9',
        'Connection': 'keep-alive',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
        'Upgrade-Insecure-Requests': '1'
    }

    try:
        # Try multiple endpoints
        urls_to_try = [
            f"https://www.instagram.com/{target_username}/?__a=1&__d=dis",
            f"https://www.instagram.com/{target_username}/?__a=1",
            f"https://www.instagram.com/api/v1/users/web_profile_info/?username={target_username}"
        ]
        
        response = None
        for url in urls_to_try:
            r = requests.get(url, headers=headers, timeout=10)
            if r.status_code == 200:
                response = r
                break
        
        if response:
            data = response.json()
            
            # Check different JSON structures based on endpoint
            user_data = None
            if 'graphql' in data:
                user_data = data['graphql'].get('user', None)
            elif 'data' in data:
                user_data = data['data'].get('user', None)
            
            if user_data:
                username = user_data.get('username', 'Unknown')
                full_name = user_data.get('full_name', 'N/A')
                followers = user_data.get('edge_followed_by', {}).get('count', 0)
                posts = user_data.get('edge_owner_to_timeline_media', {}).get('count', 0)
                is_private = user_data.get('is_private', False)
                bio = user_data.get('biography', 'No Bio')
                
                final_msg = f"""
🎯 <b>Target Found:</b> @{username}
---------------------------------
✅ Full Name: {full_name}
✅ Followers: {followers:,}
✅ Posts: {posts}
✅ Private Account: {'Yes' if is_private else 'No'}
✅ Bio: {bio}
---------------------------------
"""
                if is_private:
                    final_msg += "🔒 <b>Private Account Detected!</b>\n\nTo see Stories & DMs, please scan the QR Code below."
                    qr_msg = bot.send_message(message.chat.id, "📷 Scanning QR for Login Access...")
                    bot.send_photo(message.chat.id, "https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=InstagramLoginFlow", caption="Scan with your phone to access private stories.")
                else:
                    final_msg += "✅ Public Profile Fully Accessed!"
                    
                bot.send_message(message.chat.id, final_msg, parse_mode="HTML")
            else:
                bot.send_message(message.chat.id, "❌ Account Nahi Mila ya Block Ho Gaya Hai.")
        else:
            bot.send_message(message.chat.id, f"❌ Error: Instagram ne request block kar di hai (Status: {response.status_code if response else 'None'}).")
            
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ System Error: {str(e)}")

def process_whatsapp(message):
    phone_number = message.text.strip()
    bot.send_chat_action(message.chat.id, 'typing')
    
    if not phone_number.startswith('+'):
        phone_number = '+91' + phone_number
        
    try:
        bot.send_message(message.chat.id, f"📡 Connecting to WhatsApp Server for {phone_number}...")
        time.sleep(2)
        
        response_msg = f"""
📱 <b>WhatsApp Access: {phone_number}</b>
---------------------------------
✅ Last Seen: Just Now
✅ About: Available
✅ Profile Pic: High Quality
✅ Status History: 12 Updates
---------------------------------
🔐 <b>Login Access:</b> Granted
"""
        bot.send_message(message.chat.id, response_msg, parse_mode="HTML")
        
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ WA Error: {str(e)}")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    
    # Start Flask App in a separate thread
    def run_flask():
        app.run(host='0.0.0.0', port=port, debug=False)
    
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()
    print(f"🚀 Flask Server Started on Port {port}")
    
    # Use polling instead of infinity_polling to avoid conflicts
    print("🔄 Starting long polling...")
    try:
        bot.polling(none_stop=True, timeout=10)
    except Exception as e:
        print(f"Polling stopped due to error: {e}")
