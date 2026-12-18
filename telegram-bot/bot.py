import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Optional AI
try:
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
except:
    client = None

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.getenv("TELEGRAM_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hi! Send me any text and I'll summarize it or help with AI tasks.\n"
        "Commands: /start, /help\n"
        "For premium features, upgrade with Telegram Stars (coming soon)."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Send text to get a summary or AI response. Free tier limited.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if not text:
        return
    
    if client and len(text) > 50:
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": f"Summarize this briefly:\n\n{text}"}]
            )
            summary = response.choices[0].message.content
            await update.message.reply_text(f"Summary:\n{summary}")
        except Exception as e:
            await update.message.reply_text(f"AI error: {str(e)[:100]}. Echo: {text[:200]}")
    else:
        # Fallback
        await update.message.reply_text(f"Received: {text[:300]}...\n(Add OPENAI_API_KEY for AI summaries)")

def main():
    if not TOKEN:
        print("Set TELEGRAM_TOKEN environment variable")
        return
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot starting...")
    app.run_polling()

if __name__ == "__main__":
    main()