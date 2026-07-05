from database_connection import connection

def login(username, password):
    try:
        cursor = connection.cursor(dictionary=True)
        query = "SELECT * FROM admins WHERE username = %s AND password = %s"
        cursor.execute(query, (username, password))
        admin_record = cursor.fetchone()
        cursor.close()
        return admin_record is not None
    except Exception as e:
        print(f"Login error: {e}")
        return False
