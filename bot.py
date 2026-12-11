import os
from telegram import Update
from telegram.ext import Updater, CommandHandler, ContextTypes

# 👇👇👇 TUMHARA ID YAHAN HAI 👇👇👇
ADMIN_ID = 7577224938 

TOKEN = os.getenv('BOT_TOKEN')

if not TOKEN:
    print("❌ ERROR: BOT_TOKEN is missing in Environment Variables!")
    exit(1)

def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id == ADMIN_ID:
        update.message.reply_text("✅ *Admin Access Granted*\nBot is running.")
    else:
        update.message.reply_text("❌ Access Denied.")

def main():
    try:
        updater = Updater(token=TOKEN, use_context=True)
        dispatcher = updater.dispatcher
        dispatcher.add_handler(CommandHandler("start", start))
        
        print("🚀 Bot started successfully!")
        updater.start_polling()
        updater.idle()
    except Exception as e:
        print(f"❌ Error starting bot: {e}")

if __name__ == '__main__':
    main()
