# gmail-tg-bot

A simple bot that forwards your Gmail messages to your Telegram account.

## Features

- Automatically checks for new emails every 60 seconds
- Sends only new messages (tracks last message ID)
- Clean and simple code structure

## Usage

1. Configure your telegram bot token, receiver ID and gmail credentials in `config.py`
2. Run `python -m pip install -r requirements.txt`
3. Run `python main.py`

## Files

- `main.py` - Main bot logic
- `config.py` - Configuration (token, email credentials)
- `receive_mail.py` - Email receiving functions
- `format_mail.py` - Email formatting functions
- `requirements.txt` - Python dependencies

## Troubleshooting

You may need to create an app password for your Gmail account: https://support.google.com/accounts/answer/185833

Make sure to use the App Password (not your regular Gmail password) in `config.py`.
