import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Hardik@123",
        database="passport"
    )

    if conn.is_connected():
        print("✅ MySQL is CONNECTED to VS Code / Python")

    conn.close()

except Exception as e:
    print("❌ MySQL connection FAILED")
    print(e)
