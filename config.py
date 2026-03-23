import os
from dotenv import load_dotenv

load_dotenv()

WATCH_FOLDER = os.getenv("WATCH_FOLDER", "./watch_folder")
PROCESSED_FOLDER = os.getenv("PROCESSED_FOLDER", "./processed")

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# schedule config - cron style
SCHEDULE_HOUR = int(os.getenv("SCHEDULE_HOUR", 8))
SCHEDULE_MINUTE = int(os.getenv("SCHEDULE_MINUTE", 0))

# TODO: add support for multiple chat IDs (team notifications)
