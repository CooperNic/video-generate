# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

AI video generation tool using OpenAI's Sora model via the `proxyapi.ru` proxy. Provides two interfaces:
- **Flask web app** (`app.py`) — browser UI with real-time progress tracking
- **Telegram bot** (`bot.py`) — chat-based interface with inline progress bar updates

## Setup

```bash
cd video_generate-master
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Configure `.env`:
```
API_KEY=<proxyapi.ru key>
BOT_TOKEN=<Telegram bot token>
```

## Running

```bash
# Web app (runs on port 5000)
python app.py

# Telegram bot
python bot.py

# CLI one-shot generation (saves to video.mp4)
python request.py

# Generate QR code for a download URL
python gen_qr-code.py
```

## Architecture

All video generation calls use the OpenAI client pointed at `https://api.proxyapi.ru/openai/v1` with model `sora-2` generating 4-second clips.

**Task lifecycle** (same pattern in both `app.py` and `bot.py`):
1. `client.videos.create(...)` — submits the job, returns a video object with `.id` and `.status`
2. Poll `client.videos.retrieve(video.id)` every 5 seconds while `status in ("in_progress", "queued")`
3. On completion, download with `client.videos.download_content(video.id, variant="video")` and save via `.write_to_file(path)`
4. Each generation runs in a `threading.Thread` (daemon); state is kept in an in-memory dict (`tasks` in `app.py`, `user_tasks` in `bot.py`)

**Web app specifics** (`app.py`):
- `POST /generate` — starts a task, returns `{task_id}`
- `GET /status/<task_id>` — returns current status/progress (polled every 2s by the frontend)
- `GET /download/<task_id>` — serves the saved `video_{task_id}.mp4` via `send_file`
- Frontend in `templates/index.html` polls the status endpoint and shows a CSS progress bar

**Telegram bot specifics** (`bot.py`):
- One active task per user enforced via `user_tasks` state check
- Progress shown by editing a single message using `bot.edit_message_text`
- Video sent directly to chat with `bot.send_video`, then local file deleted
- Imports `generate_video` from `request.py` (though it uses its own inline implementation)

**Video file naming:**
- Web: `video_{task_id}.mp4` (saved in CWD, not cleaned up automatically)
- Bot: `video_{user_id}_{message_id}.mp4` (deleted after sending)
