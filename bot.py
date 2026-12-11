import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from flask import Flask, request, jsonify

# 👇👇👇 TUMHARA ID YAHAN HAI 👇👇👇
ADMIN_ID = 7577224938 

TOKEN = os.getenv('BOT_TOKEN')

if not TOKEN:
    print("❌ ERROR: BOT_TOKEN is missing in Environment Variables!")
    exit(1)

# Flask App Setup (Optional but helps with stability on some platforms)
app = Flask(__name__)

@app.route('/', methods=['GET'])
def health_check():
    return "Bot is running!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id == ADMIN_ID:
        await update.message.reply_text("✅ *Admin Access Granted*\nBot is running.")
    else:
        await update.message.reply_text("❌ Access Denied.")

def main():
    try:
        # Build Telegram Application
        application = (
            ApplicationBuilder()
            .token(TOKEN)
            .build()
        )
        
        # Add Handler
        application.add_handler(CommandHandler("start", start))
        
        print("🚀 Bot started successfully!")
        
        # Start Polling
        application.run_polling()
        
    except Exception as e:
        print(f"❌ Error starting bot: {e}")

if __name__ == '__main__':
    # Run Flask in a separate thread or just let it sit idle while Telegram runs
    # For simplicity on Render, we just run the bot. 
    # If you need webhook, use Flask, but polling is easier for free tier.
    main()
