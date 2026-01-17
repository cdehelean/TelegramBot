"""
Telegram Bot - Receives and displays notifications
This bot runs continuously and listens for messages/notifications
"""
import asyncio
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from config import BOT_TOKEN, validate_config

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler for /start command"""
    chat_id = update.effective_chat.id
    await update.message.reply_text(
        f"🤖 Bot is active!\n\n"
        f"Your Chat ID: `{chat_id}`\n\n"
        f"Use this Chat ID in your .env file to receive notifications.\n\n"
        f"Send me any message or use /help for more info.",
        parse_mode='Markdown'
    )
    logger.info(f"Start command received from chat {chat_id}")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler for /help command"""
    help_text = """
📋 Available Commands:
/start - Start the bot and get your Chat ID
/help - Show this help message
/status - Check bot status

💡 To send notifications:
Use the notify.py script with your message.
    """
    await update.message.reply_text(help_text)


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler for /status command"""
    await update.message.reply_text("✅ Bot is running and ready to receive notifications!")


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Echo back any text message"""
    await update.message.reply_text(f"Received: {update.message.text}")


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Log errors"""
    logger.error(f"Update {update} caused error {context.error}")


def main():
    """Main function to run the bot"""
    # Validate configuration
    try:
        validate_config()
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        print(f"\n❌ Error: {e}")
        print("\nPlease create a .env file with BOT_TOKEN and CHAT_ID")
        return

    # Create application
    application = Application.builder().token(BOT_TOKEN).build()

    # Register handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("status", status))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Register error handler
    application.add_error_handler(error_handler)

    # Start the bot
    logger.info("Starting bot...")
    print("\n🤖 Telegram Bot is starting...")
    print("Press Ctrl+C to stop the bot\n")
    
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()

