import customtkinter as ctk
from services.auth_service import AuthService
from tkinter import messagebox

class ChangePasswordView(ctk.CTkFrame):
    def __init__(self, parent, controller, user):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller
        self.user = user
        
        self.grid_columnconfigure((0,1,2), weight=1)
        
        title_label = ctk.CTkLabel(self, text="Change Password", font=ctk.CTkFont(size=24, weight="bold"))
        title_label.grid(row=0, column=0, columnspan=3, padx=20, pady=(30, 20), sticky="w")
        
        self.box = ctk.CTkFrame(self, width=400, corner_radius=10)
        self.box.grid(row=1, column=1, sticky="nsew", pady=40)
        self.box.grid_columnconfigure(0, weight=1)
        
        self.current_pwd = ctk.CTkEntry(self.box, placeholder_text="Current Password", show="*", width=250)
        self.current_pwd.grid(row=0, column=0, pady=(30, 10))
        
        self.new_pwd = ctk.CTkEntry(self.box, placeholder_text="New Password", show="*", width=250)
        self.new_pwd.grid(row=1, column=0, pady=10)
        
        self.confirm_pwd = ctk.CTkEntry(self.box, placeholder_text="Confirm New Password", show="*", width=250)
        self.confirm_pwd.grid(row=2, column=0, pady=10)
        
        self.error_label = ctk.CTkLabel(self.box, text="", text_color="red")
        self.error_label.grid(row=3, column=0, pady=5)
        
        btn = ctk.CTkButton(self.box, text="Update Password", command=self.process_change, width=250)
        btn.grid(row=4, column=0, pady=(15, 10))
        
        btn_back = ctk.CTkButton(self.box, text="Back to Profile", fg_color="transparent", hover_color=("gray70", "gray30"), command=self.controller.show_profile)
        btn_back.grid(row=5, column=0, pady=(0, 30))
        
    def process_change(self):
        cur = self.current_pwd.get()
        new = self.new_pwd.get()
        conf = self.confirm_pwd.get()
        
        self.error_label.configure(text="")
        
        success, msg = AuthService.change_password(self.user.user_id, cur, new, conf)
        if success:
            messagebox.showinfo("Success", msg)
            self.controller.controller.logout() # Force relogin using main app controller
        else:
            self.error_label.configure(text=msg)
