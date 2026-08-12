import customtkinter as ctk

class DashboardFrame(ctk.CTkFrame):
    def __init__(self, parent, controller, user):
        super().__init__(parent)
        self.controller = controller
        self.user = user
        
        # Configure layout (sidebar and main content area)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        
        # Create Sidebar
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(9, weight=1) # Spacer
        
        # Sidebar Title
        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="SecureBank", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        self.user_label = ctk.CTkLabel(self.sidebar_frame, text=f"Welcome, {self.user.username}", font=ctk.CTkFont(size=14))
        self.user_label.grid(row=1, column=0, padx=20, pady=(0, 20))
        
        # Navigation Buttons
        self.btn_account = ctk.CTkButton(self.sidebar_frame, text="My Account", command=self.show_account)
        self.btn_account.grid(row=2, column=0, padx=20, pady=10)
        
        self.btn_deposit = ctk.CTkButton(self.sidebar_frame, text="Deposit", command=self.show_deposit)
        self.btn_deposit.grid(row=3, column=0, padx=20, pady=10)
        
        self.btn_withdraw = ctk.CTkButton(self.sidebar_frame, text="Withdraw", command=self.show_withdraw)
        self.btn_withdraw.grid(row=4, column=0, padx=20, pady=10)
        
        self.btn_transfer = ctk.CTkButton(self.sidebar_frame, text="Transfer Money", command=self.show_transfer)
        self.btn_transfer.grid(row=5, column=0, padx=20, pady=10)
        
        self.btn_history = ctk.CTkButton(self.sidebar_frame, text="Transaction History", command=self.show_history)
        self.btn_history.grid(row=6, column=0, padx=20, pady=10)
        
        self.btn_profile = ctk.CTkButton(self.sidebar_frame, text="Profile", command=self.show_profile)
        self.btn_profile.grid(row=7, column=0, padx=20, pady=10)
        
        if self.user.role == 'ADMIN':
            self.btn_admin = ctk.CTkButton(self.sidebar_frame, text="Admin Dashboard", command=self.show_admin, fg_color="darkred", hover_color="red")
            self.btn_admin.grid(row=8, column=0, padx=20, pady=10)
            
        self.btn_logout = ctk.CTkButton(self.sidebar_frame, text="Logout", command=self.controller.logout, fg_color="transparent", border_width=1, text_color=("gray10", "#DCE4EE"))
        self.btn_logout.grid(row=10, column=0, padx=20, pady=20)
        
        # Main Content Area
        self.main_content = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_content.grid(row=0, column=1, sticky="nsew")
        self.main_content.grid_rowconfigure(0, weight=1)
        self.main_content.grid_columnconfigure(0, weight=1)
        
        self.current_view = None
        self.show_account()
        
    def switch_view(self, view_class, *args, **kwargs):
        if self.current_view is not None:
            self.current_view.destroy()
        
        self.current_view = view_class(self.main_content, self, *args, **kwargs)
        self.current_view.grid(row=0, column=0, sticky="nsew")
        
    # View switchers (we will pass self as controller and self.user)
    def show_account(self):
        from gui.my_account import MyAccountView
        self.switch_view(MyAccountView, self.user)
        
    def show_deposit(self):
        from gui.deposit import DepositView
        self.switch_view(DepositView, self.user)
        
    def show_withdraw(self):
        from gui.withdraw import WithdrawView
        self.switch_view(WithdrawView, self.user)
        
    def show_transfer(self):
        from gui.transfer import TransferView
        self.switch_view(TransferView, self.user)
        
    def show_history(self):
        from gui.transactions import TransactionsView
        self.switch_view(TransactionsView, self.user)
        
    def show_profile(self):
        from gui.profile import ProfileView
        self.switch_view(ProfileView, self.user)
        
    def show_admin(self):
        from gui.admin import AdminView
        self.switch_view(AdminView, self.user)
