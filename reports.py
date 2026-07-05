import pandas as pd
from database_connection import connection

def export_to_excel(filename="customer_report.xlsx"):
    try:
        query = "SELECT * FROM customers"
        df = pd.read_sql(query, connection)
        df.to_excel(filename, index=False)
        return True
    except Exception as e:
        print(f"Export error: {e}")
        return False

def get_churn_stats():
    try:
        query = "SELECT Churn, COUNT(*) as count FROM customers GROUP BY Churn"
        df = pd.read_sql(query, connection)
        return df
    except Exception as e:
        print(f"Stats error: {e}")
        return None
