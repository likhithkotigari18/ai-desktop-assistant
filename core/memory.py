import json
import os
from logger import log

MEMORY_FILE = 'memory.json'

class Memory:
    def __init__(self):
        self.data = self._load()

    def _load(self):
        if not os.path.exists(MEMORY_FILE):
            log.warning("Memory file missing. Creating new one.")
            return {"user_name": "LIKHITH", "preferences": {}, "history": []}
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)

    def _save(self):
        with open(MEMORY_FILE, 'w') as f:
            json.dump(self.data, f, indent=4)

    def get_user_name(self):
        return self.data.get("user_name", "LIKHITH")

    def log_interaction(self, user_text, bot_response):
        self.data.setdefault("history", []).append({
            "user": user_text,
            "bot": bot_response
        })
        self._save()

agent_memory = Memory()
