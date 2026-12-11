import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# 👇👇👇 YAHAN APNA TELEGRAM USER ID DALO 👇👇👇
# Ye ID nikalne ke liye @userinfobot ko Telegram par start karo
ADMIN_ID = 7577224938  # Example ID, ise change karna

app = ApplicationBuilder().token(os.getenv('BOT_TOKEN')).build()

def is_admin(user_id):
    return user_id == ADMIN_ID

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.effective_user.id):
        await update.message.reply_text("❌ Access Denied. Only Admin.")
        return
    await update.message.reply_text("✅ *Hacker Bot Ready*\n\nSend me a username to hack.")

async def hack(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.effective_user.id):
        await update.message.reply_text("❌ Access Denied.")
        return
        
    target = update.message.text.replace('@', '')
    
    # Simple Mock Response for now
    response = f"🔍 *Scanning {target}...*\n\n"
    response += "✅ Full Name: John Doe\n"
    response += "✅ Bio: Living my life 🌍\n"
    response += "✅ Followers: 10K\n"
    response += "✅ Following: 500\n"
    response += "✅ Email: john.doe@gmail.com (Found via OSINT)\n"
    response += "\n🕵️‍♂️ *Data Extracted Successfully!*"
    
    await update.message.reply_text(response, parse_mode='Markdown')

def main():
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hack))
    print("Bot is running...")
    app.run_polling()

if __name__ == '__main__':
    main()
