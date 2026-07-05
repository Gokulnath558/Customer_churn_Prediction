import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
from auth import login


class HomeScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Customer Churn System - Admin Portal")
        self.root.geometry("600x500")
        self.root.configure(bg="#f4f4f4")
        self.root.resizable(False, False)

        # Main Title
        tk.Label(
            self.root, text="CUSTOMER CHURN ANALYSIS",
            font=("Helvetica", 24, "bold"), bg="#f4f4f4", fg="#2c3e50"
        ).pack(pady=(60, 10))

        tk.Label(
            self.root, text="Administrator Login Required",
            font=("Helvetica", 10), bg="#f4f4f4", fg="#7f8c8d"
        ).pack(pady=(0, 40))

        # Form Container
        self.form_frame = tk.Frame(self.root, bg="#f4f4f4")
        self.form_frame.pack()

        # Username
        tk.Label(self.form_frame, text="Admin Username", bg="#f4f4f4", font=("Arial", 11, "bold")).pack(anchor="w")
        self.username_entry = tk.Entry(self.form_frame, font=("Arial", 12), width=35, bd=2)
        self.username_entry.pack(pady=(5, 15))

        # Password
        tk.Label(self.form_frame, text="Admin Password", bg="#f4f4f4", font=("Arial", 11, "bold")).pack(anchor="w")
        self.password_entry = tk.Entry(self.form_frame, font=("Arial", 12), width=35, bd=2, show="●")
        self.password_entry.pack(pady=(5, 20))

        # Login Button
        self.login_btn = tk.Button(
            self.root, text="SIGN IN", command=self.handle_login,
            bg="#2c3e50", fg="white", font=("Arial", 12, "bold"),
            width=25, height=2, relief="flat", cursor="hand2"
        )
        self.login_btn.pack(pady=30)

    def handle_login(self):
        user = self.username_entry.get()
        pw = self.password_entry.get()

        if not user or not pw:
            messagebox.showwarning("Warning", "Please enter credentials.")
            return

        if login(user, pw):
            # REMOVED: messagebox.showinfo("Success", "Authenticated as Administrator")
            
            # Directly launch Dashboard
            current_dir = os.path.dirname(os.path.abspath(__file__))
            dashboard_path = os.path.join(current_dir, "DASHBOARD.PY.py")

            try:
                # We use "admin" as a security token
                process = subprocess.Popen([sys.executable, dashboard_path, "admin"])
                self.root.after(200, lambda: self.check_process(process))
                self.root.withdraw()
            except Exception as e:
                messagebox.showerror("Launch Error", f"Could not start dashboard: {e}")
        else:
            messagebox.showerror("Error", "Invalid administrator credentials.")

    def check_process(self, process):
        if process.poll() is not None and process.returncode != 0:
            messagebox.showerror("Error", "System dashboard failed to start.")
            self.root.deiconify()
        else:
            # If launched successfully, destroy the login window
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = HomeScreen(root)
    root.mainloop()
