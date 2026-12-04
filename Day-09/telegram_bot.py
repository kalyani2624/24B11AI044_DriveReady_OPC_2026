
import os
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# Load both environment files
project = Path(__file__).resolve().parent.parent
load_dotenv(project / "Day-01" / ".env")
load_dotenv(Path(__file__).with_name(".env"))

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize Groq AI
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)

SYSTEM_PROMPT = """
You are SharePlate AI, a food donation assistant.
Help users understand food donation and the SharePlate process.
Never claim that an NGO is available or food is safe without verification.
Admin approval is required before confirming donations.
Keep answers simple and friendly.
"""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to SharePlate AI! 🍱\nAsk me anything about food donations."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Ask me about food donations, SharePlate, or donation approval."
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    try:
        prompt = f"{SYSTEM_PROMPT}\n\nUser: {user_message}"
        response = await asyncio.to_thread(llm.invoke, prompt)
        await update.message.reply_text(response.content)

    except Exception:
        await update.message.reply_text(
            "Sorry, I couldn't process that. Please try again."
        )


def main():
    if not TELEGRAM_TOKEN:
        raise ValueError("Telegram token missing in Day-09/.env")

    if not GROQ_API_KEY:
        raise ValueError("Groq API key missing in Day-01/.env")

    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print("SharePlate AI Telegram Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
