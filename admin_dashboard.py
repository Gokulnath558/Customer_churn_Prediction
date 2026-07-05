import tkinter as tk
from tkinter import ttk, messagebox
import user_management as um
import reports as rp
import subprocess
import sys
import pandas as pd
from database_connection import connection
from analytics import AnalyticsView

class AdminDashboard(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Administrator Control Panel")
        self.geometry("1200x800")
        self.configure(bg="#f8f9fa")
        
        # Sidebar
        self.sidebar = tk.Frame(self, bg="#2c3e50", width=250)
        self.sidebar.pack(side="left", fill="y")
        
        tk.Label(self.sidebar, text="ADMIN CONSOLE", font=("Arial", 14, "bold"), bg="#2c3e50", fg="#ecf0f1", pady=20).pack()

        self.create_sidebar_button("👥 Manage Admin Users", self.show_user_mgmt)
        self.create_sidebar_button("📂 Customer Database", self.show_customer_data)
        self.create_sidebar_button("📈 Analytics Charts", self.show_analytics)
        self.create_sidebar_button("⚙️ Model Retraining", self.show_retrain)
        
        # Main Content Area
        self.content_frame = tk.Frame(self, bg="white")
        self.content_frame.pack(side="right", expand=True, fill="both", padx=20, pady=20)
        
        self.show_user_mgmt()

    def create_sidebar_button(self, text, command):
        btn = tk.Button(self.sidebar, text=text, command=command, bg="#34495e", fg="white", relief="flat", font=("Arial", 11), pady=15, width=25, anchor="w", padx=20)
        btn.pack(fill="x", pady=1)

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_user_mgmt(self):
        self.clear_content()
        tk.Label(self.content_frame, text="System Administrators", font=("Arial", 20, "bold"), bg="white").pack(anchor="w")
        
        tool_frame = tk.Frame(self.content_frame, bg="white")
        tool_frame.pack(fill="x", pady=10)
        tk.Button(tool_frame, text="+ Add New Admin", bg="#2ecc71", fg="white", command=self.add_admin_popup).pack(side="left")

        columns = ("ID", "Username", "Created At")
        tree = ttk.Treeview(self.content_frame, columns=columns, show="headings")
        for col in columns: tree.heading(col, text=col); tree.column(col, anchor="center")
        tree.pack(fill="both", expand=True, pady=10)
        
        for u in um.get_all_users("admins"): tree.insert("", "end", values=(u['id'], u['username'], u['created_at']))

    def add_admin_popup(self):
        popup = tk.Toplevel(self); popup.title("Add Admin"); popup.geometry("300x250")
        tk.Label(popup, text="Username").pack(pady=5); u_ent = tk.Entry(popup); u_ent.pack()
        tk.Label(popup, text="Password").pack(pady=5); p_ent = tk.Entry(popup, show="*"); p_ent.pack()
        tk.Button(popup, text="Save", command=lambda: self.save_admin(u_ent.get(), p_ent.get(), popup)).pack(pady=20)

    def save_admin(self, u, p, popup):
        if um.add_system_user(u, p, "admins"): 
            popup.destroy(); self.show_user_mgmt()

    def show_customer_data(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Customer Database Management", font=("Arial", 20, "bold"), bg="white").pack(anchor="w")
        
        search_frame = tk.Frame(self.content_frame, bg="white")
        search_frame.pack(fill="x", pady=10)
        tk.Label(search_frame, text="Search by ID or Name:", bg="white").pack(side="left")
        search_ent = tk.Entry(search_frame, width=30)
        search_ent.pack(side="left", padx=10)
        tk.Button(search_frame, text="Search", command=lambda: self.fetch_customers(tree, search_ent.get())).pack(side="left")

        tree_frame = tk.Frame(self.content_frame)
        tree_frame.pack(fill="both", expand=True)
        
        columns = ("customerID", "gender", "tenure", "Contract", "MonthlyCharges", "Churn")
        tree = ttk.Treeview(tree_frame, columns=columns, show="headings")
        for col in columns: tree.heading(col, text=col); tree.column(col, width=100, anchor="center")
        tree.pack(side="left", fill="both", expand=True)
        
        sb = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
        sb.pack(side="right", fill="y"); tree.configure(yscrollcommand=sb.set)

        self.fetch_customers(tree)

    def fetch_customers(self, tree, search_term=""):
        for item in tree.get_children(): tree.delete(item)
        try:
            query = "SELECT customerID, gender, tenure, Contract, MonthlyCharges, Churn FROM customers"
            if search_term:
                query += f" WHERE customerID LIKE '%{search_term}%' OR gender LIKE '%{search_term}%'"
            df = pd.read_sql(query, connection)
            for _, row in df.iterrows():
                tree.insert("", "end", values=list(row))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def show_analytics(self):
        self.clear_content()
        AnalyticsView(self.content_frame).pack(fill="both", expand=True)

    def show_retrain(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Machine Learning Model Control", font=("Arial", 20, "bold"), bg="white").pack(anchor="w", pady=20)
        tk.Label(self.content_frame, text="Click below to retrain the churn prediction model using latest database records.", bg="white").pack(pady=10)
        tk.Button(self.content_frame, text="🚀 START RETRAINING", bg="#f39c12", fg="white", font=("Arial", 12, "bold"), pady=15, width=30, command=lambda: subprocess.run([sys.executable, "modeltrain.py"])).pack(pady=20)
