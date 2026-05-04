import schedule
import time
import threading
from logger import log

class Scheduler:
    def __init__(self):
        self._stop_event = threading.Event()
        self.thread = threading.Thread(target=self._run_scheduler, daemon=True)

    def start(self):
        log.info("Starting background scheduler...")
        self.thread.start()

    def stop(self):
        log.info("Stopping scheduler...")
        self._stop_event.set()

    def _run_scheduler(self):
        while not self._stop_event.is_set():
            schedule.run_pending()
            time.sleep(1)

agent_scheduler = Scheduler()
