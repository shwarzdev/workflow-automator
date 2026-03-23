import time
import shutil
from datetime import datetime
from pathlib import Path

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

import config
from processor import process_file
from reporter import send_report


SUPPORTED = {".csv", ".xlsx", ".xls"}


def move_to_processed(filepath):
    src = Path(filepath)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    dest = Path(config.PROCESSED_FOLDER) / f"{src.stem}_{timestamp}{src.suffix}"
    shutil.move(str(src), str(dest))
    print(f"[watcher] Moved {src.name} -> {dest.name}")
    return dest


class FileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return

        path = Path(event.src_path)
        if path.suffix.lower() not in SUPPORTED:
            return

        # give it a second to finish writing - some apps write slowly
        time.sleep(1.5)

        print(f"[watcher] Detected: {path.name}")
        try:
            stats = process_file(str(path))
            send_report(stats)
            move_to_processed(str(path))
        except Exception as e:
            print(f"[watcher] Error processing {path.name}: {e}")


def start_watching():
    watch_dir = Path(config.WATCH_FOLDER).resolve()
    watch_dir.mkdir(parents=True, exist_ok=True)
    Path(config.PROCESSED_FOLDER).mkdir(parents=True, exist_ok=True)

    print(f"[watcher] Watching {watch_dir} ...")

    handler = FileHandler()
    observer = Observer()
    observer.schedule(handler, str(watch_dir), recursive=False)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n[watcher] Stopped.")

    observer.join()


if __name__ == "__main__":
    start_watching()
