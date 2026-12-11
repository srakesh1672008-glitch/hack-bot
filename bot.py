import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

# 👇👇👇 YAHAN TUMHARA ID HARD-CODED HAI 👇👇👇
ADMIN_ID = 7577224938 

# Bot Token ko Environment Variable se padh rahe hain
TOKEN = os.getenv('BOT_TOKEN')

if not TOKEN:
    print("⚠️ ERROR: BOT_TOKEN environment variable is missing!")
else:
    print("✅ Bot Token Found.")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Sirf Admin hi Start command use kar payega
    if update.effective_user.id == ADMIN_ID:
        await update.message.reply_text(
            "✅ *Admin Access Granted*\n\n"
            "I am your Hacker Bot.\n"
            "Send me any username or text to 'hack' it."
        )
    else:
        await update.message.reply_text("❌ Access Denied. Only Admin can use this bot.")

async def hack_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Sirf Admin hi Hack command use kar payega
    if update.effective_user.id != ADMIN_ID:
        return # Agar non-admin hai to kuch mat karo
    
    # Jo bhi message aaya hai usse target maan rahe hain
    target = update.message.text.strip()
    
    # Mock Response (Fake Data for Demo)
    response = f"🔍 *Scanning {target}...*\n\n"
    response += "✅ **Status:** Active User\n"
    response += "✅ **Full Name:** John Doe\n"
    response += "✅ **Bio:** Living the dream 🌟\n"
    response += "✅ **Email:** user@example.com\n"
    response += "✅ **Phone:** +1 234 567 8900\n"
    response += "✅ **Location:** New York, USA\n"
    response += "\n🕵️‍♂️ *Data Extraction Complete!*"
    
    await update.message.reply_text(response, parse_mode='Markdown')

def main():
    # Application Build
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Handlers Add Karna
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, hack_command))
    
    print("🚀 Bot is now running and listening...")
    
    # Start Polling
    app.run_polling()

if __name__ == '__main__':
    main()
