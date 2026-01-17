# Telegram Bot Notification System

A complete Telegram bot system for receiving notifications, with a console program to send them.

## 📋 Table of Contents

- [Architecture Overview](#architecture-overview)
- [Infrastructure Requirements](#infrastructure-requirements)
- [Setup Instructions](#setup-instructions)
- [Usage](#usage)
- [How It Works](#how-it-works)

## 🏗️ Architecture Overview

```
┌─────────────────┐         ┌──────────────┐         ┌─────────────┐
│  Console App    │────────▶│ Telegram API │────────▶│  Your Bot   │
│  (notify.py)    │  HTTP   │   (Cloud)    │  HTTP   │  (bot.py)   │
└─────────────────┘         └──────────────┘         └─────────────┘
                                      │
                                      │
                            ┌─────────▼─────────┐
                            │  Telegram Servers │
                            │  (Message Queue)  │
                            └───────────────────┘
```

### Components

1. **Telegram Bot (`bot.py`)**
   - Runs continuously, listening for messages
   - Receives notifications via Telegram API
   - Can respond to commands and display messages
   - Uses long polling to receive updates

2. **Notification Sender (`notify.py`)**
   - Console application
   - Sends messages to Telegram via Bot API
   - Can be integrated into scripts, cron jobs, or other applications

3. **Configuration (`config.py`)**
   - Manages bot token and chat ID
   - Loads from environment variables or `.env` file

## 🔧 Infrastructure Requirements

### 1. **Telegram Account**
   - You need a Telegram account (free)
   - Telegram app installed on your device

### 2. **Bot Token (from BotFather)**
   - Create a bot via @BotFather on Telegram
   - Get a unique bot token
   - This token authenticates your bot

### 3. **Chat ID**
   - Your personal Telegram chat ID
   - Used to identify where to send notifications
   - Obtained by running the bot and using `/start` command

### 4. **Python Environment**
   - Python 3.8 or higher
   - Required packages (see `requirements.txt`)

### 5. **Network Access**
   - Internet connection
   - Access to Telegram API (api.telegram.org)
   - No firewall blocking HTTPS (port 443)

### 6. **Runtime Requirements**
   - The bot (`bot.py`) needs to run continuously (can run on server, VPS, or your machine)
   - For production: Consider running as a service (systemd, supervisor, etc.)

## 🚀 Setup Instructions

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Create Your Telegram Bot

1. Open Telegram and search for **@BotFather**
2. Send the command `/newbot`
3. Follow the instructions:
   - Choose a name for your bot
   - Choose a username (must end with 'bot', e.g., `my_notification_bot`)
4. BotFather will give you a **token** (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### Step 3: Get Your Chat ID

**Option A: Using the bot**
1. Create `.env` file with your BOT_TOKEN
2. Run the bot: `python bot.py`
3. In Telegram, search for your bot by username
4. Send `/start` command
5. The bot will reply with your Chat ID

**Option B: Using @userinfobot**
1. Search for `@userinfobot` on Telegram
2. Send `/start`
3. It will reply with your Chat ID

### Step 4: Configure Environment

1. Copy the example file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your values:
   ```
   BOT_TOKEN=your_actual_bot_token_here
   CHAT_ID=your_actual_chat_id_here
   ```

### Step 5: Test the Bot

1. Start the bot:
   ```bash
   python bot.py
   ```

2. In another terminal, send a test notification:
   ```bash
   python notify.py "Hello, this is a test!"
   ```

3. Check your Telegram - you should receive the message!

## 📖 Usage

### Running the Bot

```bash
python bot.py
```

The bot will run continuously, listening for messages. Press `Ctrl+C` to stop.

### Sending Notifications

**Basic usage:**
```bash
python notify.py "Your notification message here"
```

**Interactive mode:**
```bash
python notify.py -i
```

**With Markdown formatting:**
```bash
python notify.py "**Alert:** Server is down!" --markdown
```

**With HTML formatting:**
```bash
python notify.py "<b>Alert:</b> Server is down!" --html
```

### Integration Examples

**In a Python script:**
```python
import subprocess
subprocess.run(['python', 'notify.py', 'Task completed successfully'])
```

**In a bash script:**
```bash
#!/bin/bash
python notify.py "Backup completed at $(date)"
```

**In a cron job:**
```cron
0 9 * * * cd /path/to/TelegramBot && python notify.py "Daily report ready"
```

## 🔍 How It Works

### Telegram Bot API

Telegram provides a RESTful API for bots:
- **Base URL**: `https://api.telegram.org/bot<TOKEN>/`
- **Methods**: `sendMessage`, `getUpdates`, etc.
- **Protocol**: HTTPS (secure)

### Bot Operation (Long Polling)

1. Bot sends HTTP request: `getUpdates`
2. Telegram holds the request until there's an update
3. When update arrives (new message, command, etc.), Telegram responds
4. Bot processes the update
5. Bot immediately sends another `getUpdates` request
6. This creates a continuous connection

### Notification Flow

1. **Console app** (`notify.py`) calls Telegram API:
   ```
   POST https://api.telegram.org/bot<TOKEN>/sendMessage
   Body: { "chat_id": <CHAT_ID>, "text": "Your message" }
   ```

2. **Telegram servers** receive the request and queue the message

3. **Your bot** (`bot.py`) receives the message via `getUpdates`

4. **You see** the notification in your Telegram app

### Security Considerations

- **Bot Token**: Keep it secret! Never commit to version control
- **Chat ID**: Also sensitive - identifies your personal chat
- **`.env` file**: Add to `.gitignore` to prevent accidental commits
- **Rate Limits**: Telegram has rate limits (30 messages/second per bot)

## 🛠️ Advanced Usage

### Running Bot as a Service (Linux)

Create a systemd service file (`/etc/systemd/system/telegram-bot.service`):

```ini
[Unit]
Description=Telegram Notification Bot
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/path/to/TelegramBot
ExecStart=/usr/bin/python3 /path/to/TelegramBot/bot.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Then:
```bash
sudo systemctl enable telegram-bot
sudo systemctl start telegram-bot
```

### Environment Variables (Alternative to .env)

You can also set environment variables directly:

```bash
export BOT_TOKEN="your_token"
export CHAT_ID="your_chat_id"
python bot.py
```

## 📝 Notes

- The bot must be running to receive notifications (it's the receiver)
- `notify.py` can work independently - it directly calls Telegram API
- For production, consider using webhooks instead of long polling
- Telegram API is free and has generous rate limits

## 🐛 Troubleshooting

**Bot not starting:**
- Check BOT_TOKEN is correct
- Verify internet connection
- Check if port 443 is accessible

**Notifications not received:**
- Verify CHAT_ID is correct
- Ensure bot is running
- Check bot token permissions

**Import errors:**
- Run `pip install -r requirements.txt`
- Ensure Python 3.8+ is installed

## 📚 Resources

- [Telegram Bot API Documentation](https://core.telegram.org/bots/api)
- [python-telegram-bot Library](https://python-telegram-bot.org/)
- [BotFather Commands](https://core.telegram.org/bots#6-botfather)

