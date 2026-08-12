import customtkinter as ctk
from services.audit_service import AuditService
from repositories.user_repository import UserRepository

class AdminView(ctk.CTkFrame):
    def __init__(self, parent, controller, user):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller
        self.user = user
        
        # Verify admin
        if self.user.role != 'ADMIN':
            ctk.CTkLabel(self, text="UNAUTHORIZED ACCESS", text_color="red", font=ctk.CTkFont(size=30, weight="bold")).pack(pady=50)
            return
            
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(self, text="Admin Dashboard", font=ctk.CTkFont(size=24, weight="bold"), text_color="darkred")
        title_label.grid(row=0, column=0, padx=20, pady=(30, 10), sticky="w")
        
        # Tabs for Users and Audit Logs
        self.tabview = ctk.CTkTabview(self)
        self.tabview.grid(row=2, column=0, padx=20, pady=10, sticky="nsew")
        
        self.tabview.add("Audit Logs")
        self.tabview.add("Users")
        
        self.setup_audit_logs()
        self.setup_users()
        
    def setup_audit_logs(self):
        tab = self.tabview.tab("Audit Logs")
        tab.grid_columnconfigure(0, weight=1)
        tab.grid_rowconfigure(0, weight=1)
        
        scroll = ctk.CTkScrollableFrame(tab)
        scroll.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        scroll.grid_columnconfigure(3, weight=1)
        
        logs = AuditService.get_audit_logs(limit=200)
        
        # Headers
        ctk.CTkLabel(scroll, text="Time", font=ctk.CTkFont(weight="bold")).grid(row=0, column=0, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(scroll, text="User", font=ctk.CTkFont(weight="bold")).grid(row=0, column=1, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(scroll, text="Action", font=ctk.CTkFont(weight="bold")).grid(row=0, column=2, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(scroll, text="Details", font=ctk.CTkFont(weight="bold")).grid(row=0, column=3, sticky="w", padx=5, pady=2)
        
        for i, log in enumerate(logs, start=1):
            date_str = log['created_at'].strftime("%Y-%m-%d %H:%M:%S") if log['created_at'] else "Unknown"
            username = log['username'] if log['username'] else "System/Unknown"
            
            ctk.CTkLabel(scroll, text=date_str).grid(row=i, column=0, sticky="w", padx=5, pady=2)
            ctk.CTkLabel(scroll, text=username).grid(row=i, column=1, sticky="w", padx=5, pady=2)
            ctk.CTkLabel(scroll, text=log['action']).grid(row=i, column=2, sticky="w", padx=5, pady=2)
            ctk.CTkLabel(scroll, text=log['details']).grid(row=i, column=3, sticky="w", padx=5, pady=2)

    def setup_users(self):
        tab = self.tabview.tab("Users")
        tab.grid_columnconfigure(0, weight=1)
        tab.grid_rowconfigure(0, weight=1)
        
        scroll = ctk.CTkScrollableFrame(tab)
        scroll.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        
        users = UserRepository.get_all_users()
        
        # Headers
        ctk.CTkLabel(scroll, text="ID", font=ctk.CTkFont(weight="bold")).grid(row=0, column=0, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(scroll, text="Username", font=ctk.CTkFont(weight="bold")).grid(row=0, column=1, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(scroll, text="Role", font=ctk.CTkFont(weight="bold")).grid(row=0, column=2, sticky="w", padx=5, pady=2)
        ctk.CTkLabel(scroll, text="Status", font=ctk.CTkFont(weight="bold")).grid(row=0, column=3, sticky="w", padx=5, pady=2)
        
        for i, u in enumerate(users, start=1):
            ctk.CTkLabel(scroll, text=str(u.user_id)).grid(row=i, column=0, sticky="w", padx=5, pady=2)
            ctk.CTkLabel(scroll, text=u.username).grid(row=i, column=1, sticky="w", padx=5, pady=2)
            ctk.CTkLabel(scroll, text=u.role).grid(row=i, column=2, sticky="w", padx=5, pady=2)
            ctk.CTkLabel(scroll, text=u.status).grid(row=i, column=3, sticky="w", padx=5, pady=2)
