import customtkinter as ctk
from services.account_service import AccountService

class TransactionsView(ctk.CTkFrame):
    def __init__(self, parent, controller, user):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller
        self.user = user
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(self, text="Transaction History", font=ctk.CTkFont(size=24, weight="bold"))
        title_label.grid(row=0, column=0, padx=20, pady=(30, 10), sticky="w")
        
        # Scrollable Frame for transactions
        self.scroll_frame = ctk.CTkScrollableFrame(self, corner_radius=10)
        self.scroll_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        self.scroll_frame.grid_columnconfigure(0, weight=1)
        
        self.load_transactions()
        
    def load_transactions(self):
        transactions = AccountService.get_account_history(self.user.user_id)
        
        if not transactions:
            ctk.CTkLabel(self.scroll_frame, text="No transactions found.").grid(row=0, column=0, pady=20)
            return
            
        # Create a header
        header_frame = ctk.CTkFrame(self.scroll_frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        header_frame.grid_columnconfigure((0,1,2,3,4), weight=1)
        
        ctk.CTkLabel(header_frame, text="Date", font=ctk.CTkFont(weight="bold")).grid(row=0, column=0, sticky="w", padx=5)
        ctk.CTkLabel(header_frame, text="Type", font=ctk.CTkFont(weight="bold")).grid(row=0, column=1, sticky="w", padx=5)
        ctk.CTkLabel(header_frame, text="Amount", font=ctk.CTkFont(weight="bold")).grid(row=0, column=2, sticky="e", padx=5)
        ctk.CTkLabel(header_frame, text="Balance After", font=ctk.CTkFont(weight="bold")).grid(row=0, column=3, sticky="e", padx=5)
        ctk.CTkLabel(header_frame, text="Reference", font=ctk.CTkFont(weight="bold")).grid(row=0, column=4, sticky="e", padx=5)
        
        for i, txn in enumerate(transactions, start=1):
            row_frame = ctk.CTkFrame(self.scroll_frame)
            row_frame.grid(row=i, column=0, sticky="ew", pady=2)
            row_frame.grid_columnconfigure((0,1,2,3,4), weight=1)
            
            # Format date safely
            date_str = txn.created_at.strftime("%Y-%m-%d %H:%M:%S") if txn.created_at else "Unknown"
            
            color = "red" if txn.transaction_type in ['WITHDRAWAL', 'TRANSFER_OUT'] else "#2ecc71"
            
            ctk.CTkLabel(row_frame, text=date_str).grid(row=0, column=0, sticky="w", padx=5, pady=10)
            ctk.CTkLabel(row_frame, text=txn.transaction_type).grid(row=0, column=1, sticky="w", padx=5, pady=10)
            ctk.CTkLabel(row_frame, text=f"${txn.amount:,.2f}", text_color=color).grid(row=0, column=2, sticky="e", padx=5, pady=10)
            ctk.CTkLabel(row_frame, text=f"${txn.balance_after:,.2f}").grid(row=0, column=3, sticky="e", padx=5, pady=10)
            ctk.CTkLabel(row_frame, text=txn.reference_code, font=ctk.CTkFont(size=10)).grid(row=0, column=4, sticky="e", padx=5, pady=10)
