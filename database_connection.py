import mysql.connector

# Removed all print/write statements to prevent "OSError: [Errno 22] Invalid argument"
# This error occurs when a subprocess attempts to write to a closed/invalid console pipe.

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="opgokul558",
        database="customer_churn"
    )
except Exception:
    # Silent failure for the module import; errors will be handled by the logic using the connection
    connection = None
