# AI Video Generator

Python project for generating short AI videos through the Sora API via `proxyapi.ru`.

The project includes two interfaces:
- Flask web app with progress tracking and file download
- Telegram bot with inline progress updates

## Features

- Creates 4-second videos from a text prompt
- Polls generation status until completion
- Downloads generated video files locally
- Supports browser and Telegram usage flows

## Project Structure

- `app.py` - Flask web interface
- `bot.py` - Telegram bot
- `request.py` - one-shot CLI generation script
- `gen_qr-code.py` - QR code generator for download links
- `templates/index.html` - frontend for the web app

## Requirements

- Python 3.10+
- `proxyapi.ru` API key
- Telegram bot token for bot mode

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a local `.env` file based on `.env.example`:

```env
API_KEY=your_proxyapi_key_here
BOT_TOKEN=your_telegram_bot_token_here
```

## Run

Start the web app:

```bash
python3 app.py
```

Start the Telegram bot:

```bash
python3 bot.py
```

Run one-off generation from CLI:

```bash
python3 request.py
```

Generate a QR code:

```bash
python3 gen_qr-code.py
```

## Notes

- Generated videos are saved locally and are not committed to Git.
- The local `.env` file is ignored to keep secrets out of GitHub.
- The web app runs on port `5000` by default.
