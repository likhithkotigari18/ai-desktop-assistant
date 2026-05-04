from logger import log

def add_reminder(time_str, message):
    log.info(f"Reminder stub: Will remind you to '{message}' at {time_str}.")
    return f"I have set a reminder for {time_str}."
