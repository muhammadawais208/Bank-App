import customtkinter as ctk

class ProfileView(ctk.CTkFrame):
    def __init__(self, parent, controller, user):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller
        self.user = user
        
        self.grid_columnconfigure(0, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(self, text="My Profile", font=ctk.CTkFont(size=24, weight="bold"))
        title_label.grid(row=0, column=0, padx=20, pady=(30, 20), sticky="w")
        
        self.card = ctk.CTkFrame(self, corner_radius=10)
        self.card.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.card.grid_columnconfigure((0, 1), weight=1)
        
        # Display Info
        self.add_info_row(self.card, 0, "Full Name:", self.user.full_name)
        self.add_info_row(self.card, 1, "Username:", self.user.username)
        self.add_info_row(self.card, 2, "Email:", self.user.email)
        self.add_info_row(self.card, 3, "Phone:", self.user.phone)
        self.add_info_row(self.card, 4, "Role:", self.user.role)
        
        # Actions
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.grid(row=2, column=0, padx=20, pady=20, sticky="w")
        
        btn_pwd = ctk.CTkButton(btn_frame, text="Change Password", command=self.show_change_password)
        btn_pwd.grid(row=0, column=0, pady=10)
        
    def add_info_row(self, parent, row, label_text, value_text):
        ctk.CTkLabel(parent, text=label_text, font=ctk.CTkFont(weight="bold")).grid(row=row, column=0, padx=20, pady=15, sticky="e")
        ctk.CTkLabel(parent, text=value_text).grid(row=row, column=1, padx=20, pady=15, sticky="w")

    def show_change_password(self):
        from gui.change_password import ChangePasswordView
        self.controller.switch_view(ChangePasswordView, self.user)
