import sys
import threading
from core.listener import Listener
from core.speaker import Speaker
from core.brain import Brain
from gui.dashboard import JarvisDashboard
from scheduler import agent_scheduler
import config
from logger import log
from core.memory import agent_memory

class AgentCore:
    def __init__(self, dashboard):
        self.dashboard = dashboard
        self.listener = Listener(update_status_cb=self.dashboard.update_status, append_transcript_cb=self.dashboard.append_transcript)
        self.speaker = Speaker(update_ui_cb=self.dashboard.append_transcript)
        self.brain = Brain()
        self.is_running = True

    def run_loop(self):
        log.info("Agent core loop starting...")
        agent_scheduler.start()
        self.speaker.speak(f"Systems are online, {agent_memory.get_user_name()}.")
        
        while self.is_running:
            try:
                if self.listener.listen_for_wake_word(config.WAKE_WORD):
                    self.speaker.speak("Yes?")
                    
                    command = self.listener.listen_for_command()
                    
                    if command:
                        response = self.brain.process_command(command)
                        if response == "EXIT":
                            self.speaker.speak("Shutting down. Goodbye.")
                            self.dashboard.update_status("Offline")
                            # Trigger dashboard to close
                            self.dashboard.after(2000, self.dashboard.destroy)
                            break
                        if response:
                            self.speaker.speak(response)
                            agent_memory.log_interaction(command, response)
            except Exception as e:
                log.error(f"Error in main loop: {e}")
                
        agent_scheduler.stop()

def main():
    dashboard = JarvisDashboard()
    
    agent = AgentCore(dashboard)
    
    # Start agent in background thread
    agent_thread = threading.Thread(target=agent.run_loop, daemon=True)
    agent_thread.start()
    
    # Start GUI loop in main thread
    log.info("Starting dashboard GUI...")
    dashboard.mainloop()

if __name__ == "__main__":
    main()
