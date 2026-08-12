import customtkinter as ctk
from services.account_service import AccountService

class MyAccountView(ctk.CTkFrame):
    def __init__(self, parent, controller, user):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller
        self.user = user
        
        self.grid_columnconfigure(0, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(self, text="My Account Overview", font=ctk.CTkFont(size=24, weight="bold"))
        title_label.grid(row=0, column=0, padx=20, pady=(30, 20), sticky="w")
        
        # Card Frame
        self.card = ctk.CTkFrame(self, corner_radius=10)
        self.card.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.card.grid_columnconfigure((0, 1), weight=1)
        
        self.load_account_data()
        
    def load_account_data(self):
        account = AccountService.get_user_account(self.user.user_id)
        
        if not account:
            ctk.CTkLabel(self.card, text="Account information unavailable.", text_color="red").grid(row=0, column=0, padx=20, pady=20)
            return
            
        # Display data
        ctk.CTkLabel(self.card, text="Total Balance", font=ctk.CTkFont(size=16)).grid(row=0, column=0, padx=20, pady=(20, 5), sticky="w")
        ctk.CTkLabel(self.card, text=f"${account.balance:,.2f}", font=ctk.CTkFont(size=36, weight="bold"), text_color="#2ecc71").grid(row=1, column=0, padx=20, pady=(0, 20), sticky="w")
        
        ctk.CTkLabel(self.card, text="Account Number:", font=ctk.CTkFont(weight="bold")).grid(row=0, column=1, padx=20, pady=(20, 5), sticky="e")
        ctk.CTkLabel(self.card, text=account.account_number).grid(row=1, column=1, padx=20, pady=(0, 5), sticky="e")
        
        ctk.CTkLabel(self.card, text="Account Type:", font=ctk.CTkFont(weight="bold")).grid(row=2, column=1, padx=20, pady=5, sticky="e")
        ctk.CTkLabel(self.card, text=account.account_type).grid(row=3, column=1, padx=20, pady=(0, 20), sticky="e")
        
        ctk.CTkLabel(self.card, text="Status:", font=ctk.CTkFont(weight="bold")).grid(row=4, column=1, padx=20, pady=5, sticky="e")
        status_color = "#2ecc71" if account.status == 'ACTIVE' else "red"
        ctk.CTkLabel(self.card, text=account.status, text_color=status_color).grid(row=5, column=1, padx=20, pady=(0, 20), sticky="e")
        
        # Recent Transactions summary could go here below the card
