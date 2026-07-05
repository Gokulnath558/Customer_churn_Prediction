import tkinter as tk
from tkinter import ttk, messagebox
import customer_management as cm

class CustomerManagementenv(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Customer Management")
        self.geometry("900x600")
        self.configure(bg="#f2f2f2")

        # Title
        tk.Label(
            self, text="Customer Management System",
            font=("Arial", 18, "bold"), bg="#f2f2f2", fg="darkblue"
        ).pack(pady=10)

        # Main Layout
        self.main_frame = tk.Frame(self, bg="#f2f2f2")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Top Buttons (Add, Refresh, Delete)
        self.btn_frame = tk.Frame(self.main_frame, bg="#f2f2f2")
        self.btn_frame.pack(fill="x", pady=5)

        tk.Button(
            self.btn_frame, text="Refresh Data", command=self.load_data,
            bg="#2196F3", fg="white", font=("Arial", 10, "bold")
        ).pack(side="left", padx=5)

        tk.Button(
            self.btn_frame, text="Delete Selected", command=self.delete_customer,
            bg="#F44336", fg="white", font=("Arial", 10, "bold")
        ).pack(side="left", padx=5)

        # Treeview (Table)
        self.tree_frame = tk.Frame(self.main_frame)
        self.tree_frame.pack(fill="both", expand=True)

        self.tree_scroll = tk.Scrollbar(self.tree_frame)
        self.tree_scroll.pack(side="right", fill="y")

        self.tree = ttk.Treeview(
            self.tree_frame, 
            columns=("ID", "Gender", "Senior", "Partner", "Dependents", "Tenure", "Contract", "Monthly", "Total", "Churn"),
            show="headings",
            yscrollcommand=self.tree_scroll.set
        )
        self.tree_scroll.config(command=self.tree.yview)

        # Define Headings
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=80, anchor="center")

        self.tree.pack(fill="both", expand=True)
        
        self.load_data()

    def load_data(self):
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Fetch from DB
        customers = cm.get_all_customers()
        for c in customers:
            self.tree.insert("", "end", values=(
                c['customerID'], c['gender'], c['SeniorCitizen'], c['Partner'], 
                c['Dependents'], c['tenure'], c['Contract'], 
                c['MonthlyCharges'], c['TotalCharges'], c['Churn']
            ))

    def delete_customer(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a customer to delete.")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this customer?"):
            customer_id = self.tree.item(selected[0])['values'][0]
            if cm.delete_customer(customer_id):
                messagebox.showinfo("Success", "Customer deleted successfully.")
                self.load_data()
            else:
                messagebox.showerror("Error", "Failed to delete customer.")

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw() # Hide main window
    CustomerManagementenv(root).mainloop()
