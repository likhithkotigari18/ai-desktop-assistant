from skills import system_skill, web_skill, reminder_skill, ai_chat_skill, smart_home_skill, email_skill
from core.memory import agent_memory
import datetime

class Brain:
    def __init__(self):
        pass

    def process_command(self, command):
        if not command:
            return None

        # Hardcoded rule based matching
        if "what is the time" in command:
            now = datetime.datetime.now()
            return f"The current time is {now.strftime('%I:%M %p')}"
            
        elif "open notepad" in command:
            return system_skill.open_notepad()
            
        elif "open calculator" in command or "calc" in command:
            return system_skill.open_calculator()
            
        elif "lock screen" in command:
            return system_skill.lock_screen()
            
        elif "youtube" in command:
            return web_skill.open_youtube()
            
        elif "open command prompt" in command or "open cmd" in command:
            return system_skill.open_cmd()
            
        elif "open files" in command or "open explorer" in command:
            return system_skill.open_explorer()

        elif "what is the date" in command:
            today = datetime.date.today()
            return f"Today's date is {today.strftime('%B %d, %Y')}"

        elif "tell me a joke" in command:
            import random
            jokes = [
                "Why do programmers prefer dark mode? Because light attracts bugs.",
                "I would tell you a joke about UDP, but you might not get it.",
                "There are 10 types of people in the world: those who understand binary, and those who don't."
            ]
            return random.choice(jokes)
            
        elif "search" in command:
            query = command.replace("search", "").replace("for", "").strip()
            return web_skill.search_google(query)

        elif "remind me" in command:
            return reminder_skill.add_reminder("later", command)
            
        elif "turn on" in command:
            device = command.replace("turn on", "").strip()
            return smart_home_skill.toggle_device(device, True)
            
        elif "turn off" in command:
            device = command.replace("turn off", "").strip()
            return smart_home_skill.toggle_device(device, False)
            
        elif "check email" in command or "read email" in command or "check my email" in command:
            return email_skill.check_unread_emails()

        elif "stop" in command or "exit" in command or "quit" in command:
            return "EXIT"
        elif "what is my name" in command:
            return f"Your name is {agent_memory.get_user_name()}"

        else:
            # Fallback to AI
            return ai_chat_skill.ask_llm(command)

