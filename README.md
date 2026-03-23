# workflow-automator

I kept getting Excel reports from clients and had to manually open them to check the numbers every time. This watches a folder and sends me a Telegram summary whenever a new file drops. No more opening Excel at 8am.

## What it does

- Watches a folder for new `.csv` or `.xlsx` files
- Parses the file with pandas, grabs row count, column names, and basic stats (sum/avg/min/max) for numeric columns
- Sends a formatted Telegram message with the summary
- Moves the processed file to `/processed` with a timestamp so nothing gets lost

There's also `scheduler.py` if you'd rather get a single daily digest at a set time instead of pings every time a file lands.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# fill in your Telegram bot token and chat ID in .env
```

To get your Telegram chat ID: message your bot, then hit `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates` and grab the `chat.id` from the response.

## Running

**File watcher (real-time):**
```bash
python watcher.py
```

Drop a CSV or Excel file into `watch_folder/` and you'll get a Telegram message within a couple seconds.

**Scheduled daily report:**
```bash
python scheduler.py
```

Runs at 8:00 AM by default. Change `SCHEDULE_HOUR` / `SCHEDULE_MINUTE` in `.env`.

## Config

All config lives in `.env`:

| Variable | Default | Description |
|---|---|---|
| `TELEGRAM_TOKEN` | — | Bot token from @BotFather |
| `TELEGRAM_CHAT_ID` | — | Your chat ID |
| `WATCH_FOLDER` | `./watch_folder` | Folder to monitor |
| `PROCESSED_FOLDER` | `./processed` | Where to move processed files |
| `SCHEDULE_HOUR` | `8` | Hour for daily report |
| `SCHEDULE_MINUTE` | `0` | Minute for daily report |

## Notes

- Tested on Python 3.11
- Uses `python-telegram-bot` v13 (sync API) — v20+ switched to async, not worth the hassle for this
- CSV encoding: tries utf-8, latin-1, and cp1252 in order. Works for most client files
- Numeric columns only get stats if they actually have data, nulls are noted in the report
