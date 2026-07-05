import mysql.connector
from database_connection import connection

def add_customer(data):
    try:
        cursor = connection.cursor()
        columns = ", ".join(data.keys())
        placeholders = ", ".join(["%s"] * len(data))
        query = f"INSERT INTO customers ({columns}) VALUES ({placeholders})"
        cursor.execute(query, list(data.values()))
        connection.commit()
        cursor.close()
        return True
    except Exception as e:
        print(f"Error adding customer: {e}")
        return False

def get_all_customers():
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM customers LIMIT 100")
        results = cursor.fetchall()
        cursor.close()
        return results
    except Exception as e:
        print(f"Error fetching customers: {e}")
        return []

def delete_customer(customer_id):
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM customers WHERE customerID = %s", (customer_id,))
        connection.commit()
        cursor.close()
        return True
    except Exception as e:
        print(f"Error deleting customer: {e}")
        return False
