import datetime
import threading
import time

from app import digest


def _loop():
    while True:
        now = datetime.datetime.now()
        if now.hour == 7 and now.minute == 0:
            digest.send_all()
            time.sleep(60)
        time.sleep(20)


def start():
    threading.Thread(target=_loop, daemon=True).start()
