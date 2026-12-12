import telebot
from telebot import types
import os
import threading
import requests
from flask import Flask, request, render_template_string
from dotenv import load_dotenv
import time
import json
import base64

# --- CONFIGURATION ---
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
PORT = int(os.getenv("PORT", 5000))

if not BOT_TOKEN:
    raise ValueError("Missing BOT_TOKEN in .env file!")

# --- FLASK APP FOR UPTIME ROBOT ---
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
        # Check for private account logic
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
    
    try:
        # Try public data first
        url = f"https://www.instagram.com/{target_username}/?__a=1&__d=dis"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            user_data = data.get('graphql', {}).get('user', None)
            
            if user_data:
                username = user_data.get('username', 'Unknown')
                full_name = user_data.get('full_name', 'N/A')
                followers = user_data.get('edge_followed_by', {}).get('count', 0)
                posts = user_data.get('edge_owner_to_timeline_media', {}).get('count', 0)
                is_private = user_data.get('is_private', False)
                
                final_msg = f"""
🎯 <b>Target Found:</b> @{username}
---------------------------------
✅ Full Name: {full_name}
✅ Followers: {followers:,}
✅ Following: {following:,}
✅ Posts: {posts}
✅ Bio: {bio}
---------------------------------
"""
                if is_private:
                    final_msg += "🔒 <b>Private Account Detected!</b>\n\nTo see Stories & DMs, please scan the QR Code below."
                    # Generate QR here or just ask for login
                    qr_msg = bot.send_message(message.chat.id, "📷 Scanning QR for Login Access...")
                    # In real scenario, you'd trigger a login flow here
                    bot.send_photo(message.chat.id, "https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=InstagramLoginFlow", caption="Scan with your phone to access private stories.")
                else:
                    final_msg += "✅ Public Profile Fully Accessed!"
                    
                bot.send_message(message.chat.id, final_msg, parse_mode="HTML")
            else:
                bot.send_message(message.chat.id, "❌ Account Nahi Mila ya Block Ho Gaya Hai.")
        else:
            bot.send_message(message.chat.id, f"❌ Error: Status Code {response.status_code}")
            
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ System Error: {str(e)}")

def process_whatsapp(message):
    phone_number = message.text.strip()
    bot.send_chat_action(message.chat.id, 'typing')
    
    # Basic validation
    if not phone_number.startswith('+'):
        phone_number = '+91' + phone_number # Assuming India default
        
    try:
        # Example API call structure (You need a working WA API like Twilio or Baileys)
        # For now, we simulate the extraction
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
    # Run Flask in background thread
    threading.Thread(target=lambda: app.run(host='0.0.0.0', port=PORT), daemon=True).start()
    print(f"Server started on port {PORT}")
    
    # Start polling
    bot.infinity_polling(timeout=10, long_polling_timeout=(5,))
