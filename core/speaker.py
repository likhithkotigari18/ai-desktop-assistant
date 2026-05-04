import pyttsx3
import config
from logger import log

class Speaker:
    def __init__(self, update_ui_cb=None):
        self.engine = pyttsx3.init()
        voices = self.engine.getProperty('voices')
        if len(voices) > 0:
            self.engine.setProperty('voice', voices[0].id)
        self.engine.setProperty('rate', config.TTS_RATE)
        self.update_ui_cb = update_ui_cb
    
    def speak(self, text):
        log.info(f"Speaking: {text}")
        if self.update_ui_cb:
            self.update_ui_cb(f"Jarvis: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
