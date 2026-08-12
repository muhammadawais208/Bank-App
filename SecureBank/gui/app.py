import customtkinter as ctk
from gui.login import LoginFrame
from gui.register import RegisterFrame
from gui.dashboard import DashboardFrame
from utils.logger import get_logger

logger = get_logger("gui.app")

class SecureBankApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("SecureBank - Bank Management System")
        self.geometry("1000x700")
        self.minsize(800, 600)
        
        # Configure grid layout
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # State
        self.current_user = None
        self.current_frame = None
        
        # Apply theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Start with Login Frame
        self.show_login()
        
    def switch_frame(self, frame_class, *args, **kwargs):
        """Destroys current frame and loads the new one."""
        if self.current_frame is not None:
            self.current_frame.destroy()
            
        self.current_frame = frame_class(self, *args, **kwargs)
        self.current_frame.grid(row=0, column=0, sticky="nsew")
        
    def show_login(self):
        """Shows login screen."""
        self.current_user = None
        self.switch_frame(LoginFrame, self)
        
    def show_register(self):
        """Shows registration screen."""
        self.switch_frame(RegisterFrame, self)
        
    def show_dashboard(self, user):
        """Shows the main dashboard after login."""
        self.current_user = user
        self.switch_frame(DashboardFrame, self, user)

    def logout(self):
        """Logs out the user securely."""
        if self.current_user:
            logger.info(f"User {self.current_user.username} logged out manually or due to timeout.")
        self.show_login()
