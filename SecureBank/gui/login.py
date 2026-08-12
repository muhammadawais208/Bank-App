import customtkinter as ctk
from services.auth_service import AuthService
from tkinter import messagebox

class LoginFrame(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        self.grid_columnconfigure((0, 1, 2), weight=1)
        self.grid_rowconfigure((0, 1, 2, 3), weight=1)
        
        self.login_box = ctk.CTkFrame(self, width=400, corner_radius=10)
        self.login_box.grid(row=1, column=1, sticky="nsew", padx=20, pady=20)
        
        self.login_box.grid_columnconfigure(0, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(self.login_box, text="SecureBank Login", font=ctk.CTkFont(size=24, weight="bold"))
        title_label.grid(row=0, column=0, pady=(30, 20))
        
        # Error Label
        self.error_label = ctk.CTkLabel(self.login_box, text="", text_color="red")
        self.error_label.grid(row=1, column=0, pady=5)
        
        # Username
        self.username_entry = ctk.CTkEntry(self.login_box, placeholder_text="Username", width=250)
        self.username_entry.grid(row=2, column=0, pady=10)
        
        # Password
        self.password_entry = ctk.CTkEntry(self.login_box, placeholder_text="Password", show="*", width=250)
        self.password_entry.grid(row=3, column=0, pady=10)
        
        # Login Button
        login_btn = ctk.CTkButton(self.login_box, text="Login", command=self.attempt_login, width=250)
        login_btn.grid(row=4, column=0, pady=(20, 10))
        
        # Register Link
        register_btn = ctk.CTkButton(self.login_box, text="Create an Account", fg_color="transparent", 
                                     hover_color=("gray70", "gray30"), command=self.controller.show_register)
        register_btn.grid(row=5, column=0, pady=(0, 30))
        
    def attempt_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            self.error_label.configure(text="Invalid username or password.")
            return
            
        success, user, message = AuthService.login(username, password)
        if success:
            self.controller.show_dashboard(user)
        else:
            self.error_label.configure(text=message)
            self.password_entry.delete(0, 'end')
