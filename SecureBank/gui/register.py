import customtkinter as ctk
from services.auth_service import AuthService
from tkinter import messagebox

class RegisterFrame(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        self.grid_columnconfigure((0, 1, 2), weight=1)
        self.grid_rowconfigure((0, 1, 2, 3), weight=1)
        
        self.box = ctk.CTkFrame(self, width=450, corner_radius=10)
        self.box.grid(row=1, column=1, sticky="nsew", padx=20, pady=20)
        
        self.box.grid_columnconfigure(0, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(self.box, text="Open an Account", font=ctk.CTkFont(size=24, weight="bold"))
        title_label.grid(row=0, column=0, pady=(20, 10))
        
        # Error Label
        self.error_label = ctk.CTkLabel(self.box, text="", text_color="red")
        self.error_label.grid(row=1, column=0, pady=0)
        
        # Entries
        self.fullname_entry = ctk.CTkEntry(self.box, placeholder_text="Full Name", width=300)
        self.fullname_entry.grid(row=2, column=0, pady=5)
        
        self.username_entry = ctk.CTkEntry(self.box, placeholder_text="Username", width=300)
        self.username_entry.grid(row=3, column=0, pady=5)
        
        self.email_entry = ctk.CTkEntry(self.box, placeholder_text="Email Address", width=300)
        self.email_entry.grid(row=4, column=0, pady=5)
        
        self.phone_entry = ctk.CTkEntry(self.box, placeholder_text="Phone Number", width=300)
        self.phone_entry.grid(row=5, column=0, pady=5)
        
        self.password_entry = ctk.CTkEntry(self.box, placeholder_text="Password", show="*", width=300)
        self.password_entry.grid(row=6, column=0, pady=5)
        
        self.confirm_password_entry = ctk.CTkEntry(self.box, placeholder_text="Confirm Password", show="*", width=300)
        self.confirm_password_entry.grid(row=7, column=0, pady=5)
        
        # Register Button
        register_btn = ctk.CTkButton(self.box, text="Register Securely", command=self.attempt_register, width=300)
        register_btn.grid(row=8, column=0, pady=(15, 10))
        
        # Login Link
        login_btn = ctk.CTkButton(self.box, text="Already have an account? Login", fg_color="transparent", 
                                     hover_color=("gray70", "gray30"), command=self.controller.show_login)
        login_btn.grid(row=9, column=0, pady=(0, 20))

    def attempt_register(self):
        full_name = self.fullname_entry.get().strip()
        username = self.username_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        
        self.error_label.configure(text="")
        
        success, message = AuthService.register_customer(
            full_name, username, email, phone, password, confirm_password
        )
        
        if success:
            messagebox.showinfo("Success", message)
            self.controller.show_login()
        else:
            self.error_label.configure(text=message)
