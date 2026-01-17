"""
Console program to send notifications to Telegram Bot
Usage: python notify.py "Your notification message"
"""
import sys
import asyncio
import argparse
from telegram import Bot
from config import BOT_TOKEN, CHAT_ID, validate_config


async def send_notification(message: str, parse_mode: str = None):
    """
    Send a notification message to the Telegram chat
    
    Args:
        message: The message to send
        parse_mode: Optional parse mode (Markdown, HTML, etc.)
    """
    try:
        validate_config()
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        sys.exit(1)

    try:
        bot = Bot(token=BOT_TOKEN)
        await bot.send_message(chat_id=CHAT_ID, text=message, parse_mode=parse_mode)
        print(f"✅ Notification sent successfully!")
        print(f"📱 Message: {message}")
    except Exception as e:
        print(f"❌ Error sending notification: {e}")
        sys.exit(1)


def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description='Send notifications to Telegram Bot',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python notify.py "Hello, this is a test notification"
  python notify.py "Alert: Server is down!" --markdown
  python notify.py "Code deployed successfully" --html
        """
    )
    
    parser.add_argument(
        'message',
        nargs='?',
        help='The notification message to send'
    )
    
    parser.add_argument(
        '--markdown',
        action='store_true',
        help='Parse message as Markdown'
    )
    
    parser.add_argument(
        '--html',
        action='store_true',
        help='Parse message as HTML'
    )
    
    parser.add_argument(
        '-i', '--interactive',
        action='store_true',
        help='Interactive mode: enter message after running'
    )

    args = parser.parse_args()

    # Determine parse mode
    parse_mode = None
    if args.markdown:
        parse_mode = 'Markdown'
    elif args.html:
        parse_mode = 'HTML'

    # Get message
    if args.interactive:
        print("Enter your notification message (press Enter to send, Ctrl+C to cancel):")
        try:
            message = input("> ")
            if not message.strip():
                print("❌ Empty message. Exiting.")
                sys.exit(1)
        except KeyboardInterrupt:
            print("\n❌ Cancelled.")
            sys.exit(0)
    elif args.message:
        message = args.message
    else:
        parser.print_help()
        sys.exit(1)

    # Send notification
    asyncio.run(send_notification(message, parse_mode))


if __name__ == '__main__':
    main()

