import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
import pandas as pd
from database_connection import connection
from prediction import predict_customer
import user_management as um
import customer_management as cm
from analytics import AnalyticsView
import subprocess

# Force working directory
try:
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
except Exception:
    pass

class UnifiedDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Customer Churn Prediction - ADMIN")
        self.root.geometry("1300x900")
        self.root.configure(bg="#f4f7f6")
        
        # Sidebar
        self.sidebar = tk.Frame(self.root, bg="#2c3e50", width=250)
        self.sidebar.pack(side="left", fill="y")
        
        tk.Label(self.sidebar, text="ADMIN CONSOLE", font=("Arial", 14, "bold"), bg="#2c3e50", fg="#ecf0f1", pady=30).pack()

        self.create_sidebar_button("➕ Add New Customer", self.show_add_customer)
        self.create_sidebar_button("🔮 Prediction Tool", self.show_prediction)
        self.create_sidebar_button("📂 Customer Records", self.show_customer_data)
        self.create_sidebar_button("📈 Analytics Charts", self.show_analytics)
        self.create_sidebar_button("🚀 Retrain Model", self.show_retrain)
        self.create_sidebar_button("👥 System Admins", self.show_user_mgmt)
        
        tk.Frame(self.sidebar, bg="#2c3e50").pack(expand=True, fill="both")
        tk.Button(self.sidebar, text="🚪 Logout", command=self.root.destroy, bg="#c0392b", fg="white", font=("Arial", 10, "bold"), pady=10).pack(fill="x", padx=20, pady=20)

        # Content Area
        self.content_frame = tk.Frame(self.root, bg="white")
        self.content_frame.pack(side="right", expand=True, fill="both", padx=20, pady=20)

        self.show_welcome()

    def create_sidebar_button(self, text, command):
        btn = tk.Button(self.sidebar, text=text, command=command, bg="#34495e", fg="white", relief="flat", font=("Arial", 11), pady=15, width=25, anchor="w", padx=20)
        btn.pack(fill="x", pady=1)

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_welcome(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Welcome to Admin Dashboard", font=("Arial", 26, "bold"), bg="white", fg="#2c3e50").pack(pady=(200, 10))
        tk.Label(self.content_frame, text="Select an option from the sidebar to begin management.", font=("Arial", 14), bg="white", fg="gray").pack()

    def show_add_customer(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Register New Customer", font=("Arial", 22, "bold"), bg="white", fg="#2c3e50").pack(pady=10)
        canvas = tk.Canvas(self.content_frame, bg="white")
        scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=canvas.yview)
        form_frame = tk.Frame(canvas, bg="white")
        form_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=form_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.cust_vars = {"customerID": tk.StringVar(), "gender": tk.StringVar(value="Male"), "SeniorCitizen": tk.StringVar(value="0"), "Partner": tk.StringVar(value="No"), "Dependents": tk.StringVar(value="No"), "tenure": tk.StringVar(value="1"), "PhoneService": tk.StringVar(value="Yes"), "MultipleLines": tk.StringVar(value="No"), "InternetService": tk.StringVar(value="Fiber optic"), "OnlineSecurity": tk.StringVar(value="No"), "OnlineBackup": tk.StringVar(value="No"), "DeviceProtection": tk.StringVar(value="No"), "TechSupport": tk.StringVar(value="No"), "StreamingTV": tk.StringVar(value="No"), "StreamingMovies": tk.StringVar(value="No"), "Contract": tk.StringVar(value="Month-to-month"), "PaperlessBilling": tk.StringVar(value="Yes"), "PaymentMethod": tk.StringVar(value="Electronic check"), "MonthlyCharges": tk.StringVar(value="70.0"), "TotalCharges": tk.StringVar(value="70.0"), "Churn": tk.StringVar(value="No")}
        opts = {"gender": ["Male", "Female"], "SeniorCitizen": ["0", "1"], "Partner": ["Yes", "No"], "Dependents": ["Yes", "No"], "PhoneService": ["Yes", "No"], "MultipleLines": ["No", "Yes", "No phone service"], "InternetService": ["DSL", "Fiber optic", "No"], "OnlineSecurity": ["No", "Yes", "No internet service"], "OnlineBackup": ["No", "Yes", "No internet service"], "DeviceProtection": ["No", "Yes", "No internet service"], "TechSupport": ["No", "Yes", "No internet service"], "StreamingTV": ["No", "Yes", "No internet service"], "StreamingMovies": ["No", "Yes", "No internet service"], "Contract": ["Month-to-month", "One year", "Two year"], "PaperlessBilling": ["Yes", "No"], "PaymentMethod": ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"], "Churn": ["Yes", "No"]}
        r, c = 0, 0
        for label, var in self.cust_vars.items():
            tk.Label(form_frame, text=label+":", bg="white", font=("Arial", 10)).grid(row=r, column=c*2, padx=15, pady=8, sticky="e")
            if label in opts: ttk.Combobox(form_frame, textvariable=var, values=opts[label], state="readonly", width=27).grid(row=r, column=c*2+1, padx=15, pady=8)
            else: tk.Entry(form_frame, textvariable=var, width=30).grid(row=r, column=c*2+1, padx=15, pady=8)
            c += 1
            if c > 1: c = 0; r += 1
        tk.Button(form_frame, text="SAVE CUSTOMER TO DATABASE", command=self.save_new_customer, bg="#27ae60", fg="white", font=("Arial", 12, "bold"), width=40, pady=10).grid(row=r+1, column=0, columnspan=4, pady=30)

    def save_new_customer(self):
        try:
            data = {k: v.get() for k, v in self.cust_vars.items()}
            if not data["customerID"]: messagebox.showwarning("Warning", "ID is required"); return
            cursor = connection.cursor()
            cols = ", ".join(data.keys()); vals = ", ".join(["%s"] * len(data))
            cursor.execute(f"INSERT INTO customers ({cols}) VALUES ({vals})", list(data.values()))
            connection.commit(); cursor.close()
            messagebox.showinfo("Success", f"Saved {data['customerID']}")
            self.show_customer_data()
        except Exception as e: messagebox.showerror("Error", str(e))

    def show_prediction(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Churn Prediction Tool", font=("Arial", 22, "bold"), bg="white").pack(pady=10)
        canvas = tk.Canvas(self.content_frame, bg="white"); scrollbar = ttk.Scrollbar(self.content_frame, orient="vertical", command=canvas.yview); p_f = tk.Frame(canvas, bg="white")
        p_f.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all"))); canvas.create_window((0, 0), window=p_f, anchor="nw"); canvas.configure(yscrollcommand=scrollbar.set); canvas.pack(side="left", fill="both", expand=True); scrollbar.pack(side="right", fill="y")
        self.pred_vars = {"gender": tk.StringVar(value="Male"), "SeniorCitizen": tk.StringVar(value="0"), "Partner": tk.StringVar(value="No"), "Dependents": tk.StringVar(value="No"), "tenure": tk.StringVar(value="12"), "PhoneService": tk.StringVar(value="Yes"), "MultipleLines": tk.StringVar(value="No"), "InternetService": tk.StringVar(value="Fiber optic"), "OnlineSecurity": tk.StringVar(value="No"), "OnlineBackup": tk.StringVar(value="No"), "DeviceProtection": tk.StringVar(value="No"), "TechSupport": tk.StringVar(value="No"), "StreamingTV": tk.StringVar(value="No"), "StreamingMovies": tk.StringVar(value="No"), "Contract": tk.StringVar(value="Month-to-month"), "PaperlessBilling": tk.StringVar(value="Yes"), "PaymentMethod": tk.StringVar(value="Electronic check"), "MonthlyCharges": tk.StringVar(value="70.0")}
        opts = {"gender": ["Male", "Female"], "SeniorCitizen": ["0", "1"], "Partner": ["Yes", "No"], "Dependents": ["Yes", "No"], "PhoneService": ["Yes", "No"], "MultipleLines": ["No", "Yes", "No phone service"], "InternetService": ["DSL", "Fiber optic", "No"], "OnlineSecurity": ["No", "Yes", "No internet service"], "OnlineBackup": ["No", "Yes", "No internet service"], "DeviceProtection": ["No", "Yes", "No internet service"], "TechSupport": ["No", "Yes", "No internet service"], "StreamingTV": ["No", "Yes", "No internet service"], "StreamingMovies": ["No", "Yes", "No internet service"], "Contract": ["Month-to-month", "One year", "Two year"], "PaperlessBilling": ["Yes", "No"], "PaymentMethod": ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"]}
        r, c = 0, 0
        for label, var in self.pred_vars.items():
            tk.Label(p_f, text=label+":", bg="white").grid(row=r, column=c*2, padx=15, pady=8, sticky="e")
            if label in opts: ttk.Combobox(p_f, textvariable=var, values=opts[label], state="readonly", width=27).grid(row=r, column=c*2+1, padx=15, pady=8)
            else: tk.Entry(p_f, textvariable=var, width=30).grid(row=r, column=c*2+1, padx=15, pady=8)
            c += 1
            if c > 1: c = 0; r += 1
        res_l = tk.Label(p_f, text="", font=("Arial", 16, "bold"), bg="white"); res_l.grid(row=r+1, column=0, columnspan=4, pady=20)
        def do_p():
            try:
                data = {k: v.get() for k, v in self.pred_vars.items()}; data["TotalCharges"] = float(data["tenure"]) * float(data["MonthlyCharges"])
                r = predict_customer(data); res_l.config(text=f"PREDICTION: {'CHURN' if r=='Yes' else 'STAY'}", fg=("red" if r=="Yes" else "green"))
            except Exception as e: messagebox.showerror("Error", str(e))
        tk.Button(p_f, text="ANALAYZE CUSTOMER CHURN", command=do_p, bg="#2980b9", fg="white", font=("Arial", 12, "bold"), width=35, pady=10).grid(row=r+2, column=0, columnspan=4, pady=20)

    def show_customer_data(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Customer Explorer", font=("Arial", 22, "bold"), bg="white", fg="#2c3e50").pack(pady=10)
        control_frame = tk.Frame(self.content_frame, bg="white", pady=10); control_frame.pack(fill="x")
        self.filter_var = tk.StringVar(value="All Customers")
        ttk.Combobox(control_frame, textvariable=self.filter_var, values=["All Customers", "Active Customers", "Churned Customers"], state="readonly").pack(side="left", padx=10)
        s_e = tk.Entry(control_frame); s_e.pack(side="left", padx=10)
        tk.Button(control_frame, text="🔍 Search", command=lambda: self.find_cust(tree, s_e.get()), bg="#2c3e50", fg="white").pack(side="left", padx=5)
        tk.Button(control_frame, text="🗑 Delete Selected", command=lambda: self.delete_cust_record(tree), bg="#e74c3c", fg="white", font=("Arial", 9, "bold")).pack(side="right", padx=10)
        t_f = tk.Frame(self.content_frame); t_f.pack(fill="both", expand=True)
        cols = ("customerID", "gender", "tenure", "Contract", "MonthlyCharges", "Churn")
        tree = ttk.Treeview(t_f, columns=cols, show="headings")
        for c in cols: tree.heading(c, text=c); tree.column(c, width=120, anchor="center")
        tree.pack(side="left", fill="both", expand=True)
        vsb = ttk.Scrollbar(t_f, orient="vertical", command=tree.yview); vsb.pack(side="right", fill="y"); tree.configure(yscrollcommand=vsb.set)
        self.find_cust(tree)

    def find_cust(self, tree, s=""):
        for i in tree.get_children(): tree.delete(i)
        q = "SELECT customerID, gender, tenure, Contract, MonthlyCharges, Churn FROM customers"
        cond = []
        if self.filter_var.get() == "Active Customers": cond.append("Churn = 'No'")
        elif self.filter_var.get() == "Churned Customers": cond.append("Churn = 'Yes'")
        if s: cond.append(f"customerID LIKE '%{s}%'")
        if cond: q += " WHERE " + " AND ".join(cond)
        df = pd.read_sql(q, connection)
        for _, r in df.iterrows(): tree.insert("", "end", values=list(r))

    def delete_cust_record(self, tree):
        selected = tree.selection()
        if not selected: messagebox.showwarning("Warning", "Select a customer"); return
        cid = tree.item(selected[0])['values'][0]
        if messagebox.askyesno("Confirm", f"Delete {cid}?"):
            if cm.delete_customer(cid): self.find_cust(tree)

    def show_analytics(self):
        self.clear_content()
        AnalyticsView(self.content_frame).pack(fill="both", expand=True)

    def show_retrain(self):
        self.clear_content()
        tk.Label(self.content_frame, text="Model Training Console", font=("Arial", 20, "bold"), bg="white").pack(pady=30)
        tk.Button(self.content_frame, text="🚀 RETRAIN MODEL", command=lambda: subprocess.run([sys.executable, "modeltrain.py"]), bg="#f39c12", fg="white", font=("Arial", 12, "bold"), pady=15, width=35).pack()

    def show_user_mgmt(self):
        self.clear_content()
        tk.Label(self.content_frame, text="System Administrator Management", font=("Arial", 22, "bold"), bg="white", fg="#2c3e50").pack(pady=10)
        f = tk.Frame(self.content_frame, bg="white", pady=20); f.pack(fill="x")
        
        tk.Label(f, text="Admin Name:", bg="white", font=("Arial", 10)).grid(row=0, column=0, padx=5)
        u_e = tk.Entry(f); u_e.grid(row=0, column=1, padx=10)
        
        tk.Label(f, text="Admin Password:", bg="white", font=("Arial", 10)).grid(row=0, column=2, padx=5)
        p_e = tk.Entry(f, show="*"); p_e.grid(row=0, column=3, padx=10)
        
        tk.Button(f, text="➕ Add Admin", command=lambda: [um.add_system_user(u_e.get(), p_e.get(), "admins"), self.show_user_mgmt()], bg="#2ecc71", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=4, padx=10)
        
        # TABLE
        tree = ttk.Treeview(self.content_frame, columns=("ID", "Username", "Created At"), show="headings")
        for col in ["ID", "Username", "Created At"]: tree.heading(col, text=col); tree.column(col, anchor="center")
        tree.pack(fill="both", expand=True, pady=10)
        
        for u in um.get_all_users("admins"): tree.insert("", "end", values=(u['id'], u['username'], u['created_at']))

        # DELETE BUTTON FOR ADMIN
        def del_admin():
            sel = tree.selection()
            if not sel: messagebox.showwarning("Warning", "Select an admin"); return
            uid = tree.item(sel[0])['values'][0]
            if uid == 1: messagebox.showerror("Error", "Cannot delete primary admin"); return
            if messagebox.askyesno("Confirm", "Delete this admin?"):
                if um.delete_system_user(uid, "admins"): self.show_user_mgmt()

        tk.Button(self.content_frame, text="🗑 Delete Selected Admin", command=del_admin, bg="#e74c3c", fg="white", font=("Arial", 10, "bold")).pack(anchor="e", pady=10)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "admin":
        root = tk.Tk(); UnifiedDashboard(root); root.mainloop()
    else: subprocess.run([sys.executable, "HOME.py"])
