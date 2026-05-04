import speech_recognition as sr
from logger import log

class Listener:
    def __init__(self, update_status_cb=None, append_transcript_cb=None):
        self.recognizer = sr.Recognizer()
        self.update_status_cb = update_status_cb
        self.append_transcript_cb = append_transcript_cb
        
    def _status(self, text):
        if self.update_status_cb:
            self.update_status_cb(text)

    def _transcript(self, text):
        if self.append_transcript_cb:
            self.append_transcript_cb(text)

    def listen_for_wake_word(self, wake_word="jarvis"):
        with sr.Microphone() as source:
            self._status("Listening to environment...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=3)
                text = self.recognizer.recognize_google(audio).lower()
                if wake_word in text:
                    self._transcript(f"Wake word detected in: '{text}'")
                    return True
            except sr.UnknownValueError:
                pass
            except sr.RequestError as e:
                log.error(f"Could not request results; {e}")
            except sr.WaitTimeoutError:
                pass
        return False

    def listen_for_command(self):
        with sr.Microphone() as source:
            self._status("Listening for command...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                self._status("Processing audio...")
                command = self.recognizer.recognize_google(audio).lower()
                self._transcript(f"User: {command}")
                return command
            except sr.UnknownValueError:
                self._transcript("[Audio not understood]")
                return ""
            except sr.RequestError as e:
                log.error(f"Could not request results; {e}")
                return ""
            except sr.WaitTimeoutError:
                self._transcript("[Timeout listening for command]")
                return ""
