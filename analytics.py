import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import matplotlib
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from database_connection import connection

# We DO NOT use matplotlib.use('Agg') here because it can conflict with Tkinter's canvas.
# Instead, we use the Object Oriented API (Figure) to avoid popping windows.

def get_analytics_data():
    try:
        # Check if connection exists
        if connection is None:
            return None
        query = "SELECT Churn, Contract FROM customers"
        df = pd.read_sql(query, connection)
        return df
    except Exception as e:
        print(f"Analytics DB Error: {e}")
        return None

class AnalyticsView(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="white")
        
        try:
            self.df = get_analytics_data()
            
            if self.df is None or self.df.empty:
                tk.Label(self, text="⚠️ No data in database or Connection Error.", 
                         font=("Arial", 14), bg="white", fg="red").pack(pady=100)
                return

            self.setup_ui()
        except Exception as e:
            tk.Label(self, text=f"Error Loading Charts:\n{e}", 
                     font=("Arial", 12), bg="white", fg="red").pack(pady=100)

    def setup_ui(self):
        total_records = len(self.df)
        tk.Label(self, text=f"Business Intelligence Report (Base: {total_records} Records)", 
                 font=("Arial", 20, "bold"), bg="white", fg="#2c3e50").pack(pady=20)
        
        container = tk.Frame(self, bg="white")
        container.pack(fill="both", expand=True, padx=20)

        # 1. Churn Pie Chart
        try:
            fig1 = Figure(figsize=(5, 5), dpi=100)
            ax1 = fig1.add_subplot(111)
            churn_counts = self.df['Churn'].value_counts()
            if not churn_counts.empty:
                ax1.pie(churn_counts, labels=churn_counts.index, autopct='%1.1f%%', 
                        startangle=90, colors=['#2ecc71', '#e74c3c'])
                ax1.set_title("Retention Rate", fontsize=12, fontweight='bold')
            
            canvas1 = FigureCanvasTkAgg(fig1, master=container)
            canvas1.get_tk_widget().grid(row=0, column=0, padx=30)
            canvas1.draw()
        except Exception as e:
            tk.Label(container, text=f"Pie Chart Error: {e}", bg="white").grid(row=0, column=0)

        # 2. Contract Bar Chart
        try:
            fig2 = Figure(figsize=(6, 5), dpi=100)
            ax2 = fig2.add_subplot(111)
            
            counts = self.df['Contract'].value_counts()
            if not counts.empty:
                bars = ax2.bar(counts.index, counts.values, color=['#3498db', '#9b59b6', '#34495e'])
                
                for bar in bars:
                    yval = bar.get_height()
                    ax2.text(bar.get_x() + bar.get_width()/2, yval + 10, int(yval), 
                            ha='center', va='bottom', fontweight='bold')

                ax2.set_title("Contracts", fontsize=12, fontweight='bold')
                ax2.set_ylabel("Customers")
                
                for label in ax2.get_xticklabels():
                    label.set_rotation(15)
                    label.set_fontsize(8)

            fig2.tight_layout()
            canvas2 = FigureCanvasTkAgg(fig2, master=container)
            canvas2.get_tk_widget().grid(row=0, column=1, padx=30)
            canvas2.draw()
        except Exception as e:
            tk.Label(container, text=f"Bar Chart Error: {e}", bg="white").grid(row=0, column=1)

        tk.Label(self, text="Real-time data synchronization active.",
                 font=("Arial", 10, "italic"), bg="white", fg="gray").pack(pady=20)
