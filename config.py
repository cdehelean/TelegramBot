"""
Configuration management for Telegram Bot
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Telegram Bot Configuration
BOT_TOKEN = os.getenv('BOT_TOKEN', '')
CHAT_ID = os.getenv('CHAT_ID', '')

def validate_config():
    """Validate that required configuration is present"""
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN is not set. Please set it in .env file or environment variables.")
    if not CHAT_ID:
        raise ValueError("CHAT_ID is not set. Please set it in .env file or environment variables.")
    return True

