import customtkinter as ctk
from services.transfer_service import TransferService
from tkinter import messagebox

class DepositView(ctk.CTkFrame):
    def __init__(self, parent, controller, user):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller
        self.user = user
        
        self.grid_columnconfigure((0,1,2), weight=1)
        
        # Title
        title_label = ctk.CTkLabel(self, text="Deposit Funds", font=ctk.CTkFont(size=24, weight="bold"))
        title_label.grid(row=0, column=0, columnspan=3, padx=20, pady=(30, 20), sticky="w")
        
        self.box = ctk.CTkFrame(self, width=400, corner_radius=10)
        self.box.grid(row=1, column=1, sticky="nsew", pady=40)
        self.box.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(self.box, text="Amount to Deposit ($)", font=ctk.CTkFont(size=16)).grid(row=0, column=0, pady=(30, 10))
        
        self.amount_entry = ctk.CTkEntry(self.box, placeholder_text="0.00", width=200, font=ctk.CTkFont(size=20))
        self.amount_entry.grid(row=1, column=0, pady=10)
        
        self.error_label = ctk.CTkLabel(self.box, text="", text_color="red")
        self.error_label.grid(row=2, column=0, pady=5)
        
        btn = ctk.CTkButton(self.box, text="Confirm Deposit", command=self.process_deposit, width=200, height=40)
        btn.grid(row=3, column=0, pady=(20, 30))
        
    def process_deposit(self):
        amount = self.amount_entry.get().strip()
        self.error_label.configure(text="")
        
        # Ask confirmation
        if messagebox.askyesno("Confirm Deposit", f"Are you sure you want to deposit ${amount}?"):
            success, msg = TransferService.deposit(self.user.user_id, amount)
            if success:
                messagebox.showinfo("Success", msg)
                self.amount_entry.delete(0, 'end')
                # Navigate back to account overview to see new balance
                self.controller.show_account()
            else:
                self.error_label.configure(text=msg)
