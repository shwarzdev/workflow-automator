"""
Alternative to watcher.py - runs a daily report on everything in the watch folder.
Useful if you don't need real-time notifications and just want a morning digest.
"""

from pathlib import Path
from datetime import datetime

from apscheduler.schedulers.blocking import BlockingScheduler

import config
from processor import process_file
from reporter import send_report, format_report
import telegram


SUPPORTED = {".csv", ".xlsx", ".xls"}


def run_daily_report():
    watch_dir = Path(config.WATCH_FOLDER)
    files = [f for f in watch_dir.iterdir() if f.suffix.lower() in SUPPORTED]

    if not files:
        print(f"[scheduler] No files found at {datetime.now():%H:%M}")
        return

    print(f"[scheduler] Processing {len(files)} file(s)...")

    all_reports = []
    for f in files:
        try:
            stats = process_file(str(f))
            all_reports.append(format_report(stats))
        except Exception as e:
            print(f"[scheduler] Failed on {f.name}: {e}")

    if not all_reports or not config.TELEGRAM_TOKEN:
        return

    header = f"*Daily Report — {datetime.now():%Y-%m-%d}*\n{len(all_reports)} file(s) processed\n\n"
    full_message = header + "\n\n---\n\n".join(all_reports)

    bot = telegram.Bot(token=config.TELEGRAM_TOKEN)

    # TODO: same truncation issue as reporter.py, handle properly later
    if len(full_message) > 4000:
        full_message = full_message[:4000] + "\n...(truncated)"

    bot.send_message(
        chat_id=config.TELEGRAM_CHAT_ID,
        text=full_message,
        parse_mode="Markdown",
    )
    print(f"[scheduler] Daily report sent for {len(all_reports)} file(s)")


def start_scheduler():
    scheduler = BlockingScheduler()
    scheduler.add_job(
        run_daily_report,
        "cron",
        hour=config.SCHEDULE_HOUR,
        minute=config.SCHEDULE_MINUTE,
    )

    print(f"[scheduler] Will run daily at {config.SCHEDULE_HOUR:02d}:{config.SCHEDULE_MINUTE:02d}")
    print("[scheduler] Press Ctrl+C to stop.")

    try:
        scheduler.start()
    except KeyboardInterrupt:
        print("\n[scheduler] Stopped.")


if __name__ == "__main__":
    start_scheduler()
