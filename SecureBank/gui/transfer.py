import customtkinter as ctk
from services.transfer_service import TransferService
from tkinter import messagebox

class TransferView(ctk.CTkFrame):
    def __init__(self, parent, controller, user):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller
        self.user = user
        
        self.grid_columnconfigure((0,1,2), weight=1)
        
        # Title
        title_label = ctk.CTkLabel(self, text="Transfer Funds", font=ctk.CTkFont(size=24, weight="bold"))
        title_label.grid(row=0, column=0, columnspan=3, padx=20, pady=(30, 20), sticky="w")
        
        self.box = ctk.CTkFrame(self, width=450, corner_radius=10)
        self.box.grid(row=1, column=1, sticky="nsew", pady=40)
        self.box.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(self.box, text="Receiver Account Number", font=ctk.CTkFont(size=14)).grid(row=0, column=0, pady=(30, 5))
        self.account_entry = ctk.CTkEntry(self.box, placeholder_text="e.g. 1234567890", width=250)
        self.account_entry.grid(row=1, column=0, pady=5)
        
        ctk.CTkLabel(self.box, text="Amount to Transfer ($)", font=ctk.CTkFont(size=14)).grid(row=2, column=0, pady=(15, 5))
        self.amount_entry = ctk.CTkEntry(self.box, placeholder_text="0.00", width=250, font=ctk.CTkFont(size=18))
        self.amount_entry.grid(row=3, column=0, pady=5)
        
        self.error_label = ctk.CTkLabel(self.box, text="", text_color="red")
        self.error_label.grid(row=4, column=0, pady=10)
        
        btn = ctk.CTkButton(self.box, text="Confirm Transfer", command=self.process_transfer, width=250, height=40)
        btn.grid(row=5, column=0, pady=(20, 30))
        
    def process_transfer(self):
        receiver_account = self.account_entry.get().strip()
        amount = self.amount_entry.get().strip()
        
        self.error_label.configure(text="")
        
        if not receiver_account:
            self.error_label.configure(text="Please enter receiver account number.")
            return
            
        # Ask confirmation
        if messagebox.askyesno("Confirm Transfer", f"Are you sure you want to transfer ${amount} to account {receiver_account}?"):
            success, msg = TransferService.transfer(self.user.user_id, receiver_account, amount)
            if success:
                messagebox.showinfo("Success", msg)
                self.account_entry.delete(0, 'end')
                self.amount_entry.delete(0, 'end')
                self.controller.show_account()
            else:
                self.error_label.configure(text=msg)
