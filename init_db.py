import mysql.connector
from database_connection import connection

def initialize_database():
    try:
        cursor = connection.cursor()
        
        # Create Tables
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS admins (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        # Insert Default Admin
        cursor.execute("SELECT * FROM admins WHERE username = 'admin'")
        if not cursor.fetchone():
            cursor.execute("INSERT INTO admins (username, password) VALUES ('admin', 'admin123')")
            print("Default admin created: admin / admin123")
        
        # Insert Default User
        cursor.execute("SELECT * FROM users WHERE username = 'user'")
        if not cursor.fetchone():
            cursor.execute("INSERT INTO users (username, password) VALUES ('user', 'user123')")
            print("Default user created: user / user123")

        connection.commit()
        print("Database tables and default users are ready.")
        cursor.close()
        
    except Exception as e:
        print(f"Error initializing database: {e}")

if __name__ == "__main__":
    initialize_database()
