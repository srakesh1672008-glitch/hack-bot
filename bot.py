import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# 👇👇👇 TUMHARA ID YAHAN HAI 👇👇👇
ADMIN_ID = 7577224938 

TOKEN = os.getenv('BOT_TOKEN')

if not TOKEN:
    print("❌ ERROR: BOT_TOKEN is missing in Environment Variables!")
    exit(1)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id == ADMIN_ID:
        await update.message.reply_text("✅ *Admin Access Granted*\nBot is running.")
    else:
        await update.message.reply_text("❌ Access Denied.")

def main():
    try:
        # New Syntax for v22+
        application = (
            ApplicationBuilder()
            .token(TOKEN)
            .build()
        )
        
        # Handler Add Karna
        application.add_handler(CommandHandler("start", start))
        
        print("🚀 Bot started successfully with python-telegram-bot v22!")
        
        # Polling Start Karna
        application.run_polling()
        
    except Exception as e:
        print(f"❌ Error starting bot: {e}")

if __name__ == '__main__':
    main()
