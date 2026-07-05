from database_connection import connection

def get_all_users(table="users"):
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(f"SELECT id, username, created_at FROM {table}")
        results = cursor.fetchall()
        cursor.close()
        return results
    except Exception as e:
        print(f"Error fetching {table}: {e}")
        return []

def add_system_user(username, password, table="users"):
    try:
        cursor = connection.cursor()
        query = f"INSERT INTO {table} (username, password) VALUES (%s, %s)"
        cursor.execute(query, (username, password))
        connection.commit()
        cursor.close()
        return True
    except Exception as e:
        print(f"Error adding to {table}: {e}")
        return False

def delete_system_user(user_id, table="users"):
    try:
        cursor = connection.cursor()
        cursor.execute(f"DELETE FROM {table} WHERE id = %s", (user_id,))
        connection.commit()
        cursor.close()
        return True
    except Exception as e:
        print(f"Error deleting from {table}: {e}")
        return False
