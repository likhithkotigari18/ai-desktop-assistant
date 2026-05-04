import customtkinter as ctk
import time
from skills.smart_home_skill import get_all_devices, toggle_device
from skills.email_skill import get_emails

class JarvisDashboard(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Jarvis AI Dashboard")
        self.geometry("1000x650")
        
        # Set theme and color
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Configure layout (1 row, 2 columns)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Create Sidebar
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(5, weight=1)
        
        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="Jarvis AI", font=ctk.CTkFont(size=24, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        self.status_label = ctk.CTkLabel(self.sidebar_frame, text="Status: Offline", text_color="gray")
        self.status_label.grid(row=1, column=0, padx=20, pady=5)
        
        self.btn_dashboard = ctk.CTkButton(self.sidebar_frame, text="Dashboard", command=self.show_dashboard)
        self.btn_dashboard.grid(row=2, column=0, padx=20, pady=10)
        
        self.btn_smarthome = ctk.CTkButton(self.sidebar_frame, text="Smart Home", command=self.show_smarthome)
        self.btn_smarthome.grid(row=3, column=0, padx=20, pady=10)
        
        self.btn_emails = ctk.CTkButton(self.sidebar_frame, text="Emails", command=self.show_emails)
        self.btn_emails.grid(row=4, column=0, padx=20, pady=10)
        
        # Time display at bottom of sidebar
        self.time_label = ctk.CTkLabel(self.sidebar_frame, text="00:00:00", font=ctk.CTkFont(size=18))
        self.time_label.grid(row=6, column=0, padx=20, pady=20, sticky="s")
        
        # Frame Container
        self.main_container = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_container.grid(row=0, column=1, sticky="nsew")
        self.main_container.grid_columnconfigure(0, weight=1)
        self.main_container.grid_rowconfigure(0, weight=1)
        
        # Init Frames
        self.init_dashboard_frame()
        self.init_smarthome_frame()
        self.init_emails_frame()
        
        # Show default frame
        self.show_dashboard()
        
        self._update_clock()

    def init_dashboard_frame(self):
        self.frame_dashboard = ctk.CTkFrame(self.main_container, corner_radius=10)
        self.frame_dashboard.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.frame_dashboard.grid_columnconfigure(0, weight=1)
        self.frame_dashboard.grid_rowconfigure(1, weight=1)
        
        self.header = ctk.CTkLabel(self.frame_dashboard, text="System Logs", font=ctk.CTkFont(size=20, weight="bold"))
        self.header.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")
        
        self.transcriptbox = ctk.CTkTextbox(self.frame_dashboard, corner_radius=10, font=ctk.CTkFont(size=14))
        self.transcriptbox.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        self.transcriptbox.insert("0.0", "--- Activity Log Started ---\n")
        self.transcriptbox.configure(state="disabled")

    def init_smarthome_frame(self):
        self.frame_smarthome = ctk.CTkFrame(self.main_container, corner_radius=10)
        self.frame_smarthome.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.frame_smarthome.grid_columnconfigure((0,1), weight=1)
        
        lbl = ctk.CTkLabel(self.frame_smarthome, text="Smart Home Devices", font=ctk.CTkFont(size=20, weight="bold"))
        lbl.grid(row=0, column=0, columnspan=2, padx=20, pady=(20, 10), sticky="w")
        
        devices = get_all_devices()
        row = 1
        col = 0
        self.device_switches = {}
        for dev_name, state in devices.items():
            frame = ctk.CTkFrame(self.frame_smarthome, fg_color="gray20", corner_radius=10)
            frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            
            lbl_dev = ctk.CTkLabel(frame, text=dev_name.title(), font=ctk.CTkFont(size=16))
            lbl_dev.pack(padx=20, pady=(20,10))
            
            switch = ctk.CTkSwitch(frame, text="", command=lambda d=dev_name: self.on_device_toggle(d))
            if state:
                switch.select()
            switch.pack(padx=20, pady=(0,20))
            
            self.device_switches[dev_name] = switch
            
            col += 1
            if col > 1:
                col = 0
                row += 1

    def on_device_toggle(self, dev_name):
        state = self.device_switches[dev_name].get() == 1
        toggle_device(dev_name, state)
        self.append_transcript(f"Smart Home: Toggled {dev_name} to {'ON' if state else 'OFF'}")

    def init_emails_frame(self):
        self.frame_emails = ctk.CTkFrame(self.main_container, corner_radius=10)
        self.frame_emails.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.frame_emails.grid_columnconfigure(0, weight=1)
        self.frame_emails.grid_rowconfigure(1, weight=1)
        
        lbl = ctk.CTkLabel(self.frame_emails, text="Recent Emails", font=ctk.CTkFont(size=20, weight="bold"))
        lbl.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")
        
        self.scroll_emails = ctk.CTkScrollableFrame(self.frame_emails, fg_color="transparent")
        self.scroll_emails.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")
        self.scroll_emails.grid_columnconfigure(0, weight=1)
        
        self.refresh_emails()

    def refresh_emails(self):
        # Clear existing children
        for widget in self.scroll_emails.winfo_children():
            widget.destroy()
            
        emails = get_emails()
        for i, email in enumerate(emails):
            frame = ctk.CTkFrame(self.scroll_emails, fg_color="gray20", corner_radius=10)
            frame.grid(row=i, column=0, padx=10, pady=5, sticky="ew")
            frame.grid_columnconfigure(1, weight=1)
            
            lbl_sender = ctk.CTkLabel(frame, text=email["sender"], font=ctk.CTkFont(size=14, weight="bold"))
            lbl_sender.grid(row=0, column=0, padx=10, pady=(10,0), sticky="w")
            
            lbl_time = ctk.CTkLabel(frame, text=email["time"], font=ctk.CTkFont(size=12), text_color="gray")
            lbl_time.grid(row=0, column=1, padx=10, pady=(10,0), sticky="e")
            
            lbl_subj = ctk.CTkLabel(frame, text=email["subject"], font=ctk.CTkFont(size=14))
            lbl_subj.grid(row=1, column=0, columnspan=2, padx=10, pady=2, sticky="w")
            
            lbl_prev = ctk.CTkLabel(frame, text=email["preview"], font=ctk.CTkFont(size=12), text_color="gray")
            lbl_prev.grid(row=2, column=0, columnspan=2, padx=10, pady=(0,10), sticky="w")

    def show_dashboard(self):
        self.frame_dashboard.tkraise()
        
    def show_smarthome(self):
        self.frame_smarthome.tkraise()
        
    def show_emails(self):
        self.refresh_emails()
        self.frame_emails.tkraise()

    def _update_clock(self):
        current_time = time.strftime("%H:%M:%S")
        self.time_label.configure(text=current_time)
        self.after(1000, self._update_clock)

    def update_status(self, status_text):
        self.status_label.configure(text=f"Status: {status_text}", text_color="#2FA572" if "Listening" in status_text or "Online" in status_text else "gray")
        
    def append_transcript(self, text):
        self.transcriptbox.configure(state="normal")
        self.transcriptbox.insert("end", text + "\n")
        self.transcriptbox.see("end")
        self.transcriptbox.configure(state="disabled")
