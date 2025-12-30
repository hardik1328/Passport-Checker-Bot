from database_manager import DatabaseManager

def setup():
    db = DatabaseManager()

    # 1. Initialize Database and Table
    print("Initializing database...")
    db.init_db()

    try:
        import mysql.connector
        conn = mysql.connector.connect(**db.config)
        cursor = conn.cursor()

        # ✅ Correct & normalized customer data
        customers = [
            ('A1234567', 'JOHN DOE', 'USA', '1990-01-01'),
            ('B7654321', 'JANE SMITH', 'CANADA', '1985-05-15'),
            ('340020013', 'HAPPY', 'USA', '1980-01-01'),
            ('J8369854', 'SITA MAHA LAKSHMI RAMADUGULA', 'INDIAN', '1959-09-23'),
            ('B5000479', 'RIYA SHAH', 'INDIAN', '1998-05-05'),
            
        ]

        # Clear existing data
        cursor.execute("TRUNCATE TABLE customers")

        query = """
        INSERT INTO customers (passport_number, full_name, nationality, dob)
        VALUES (%s, %s, %s, %s)
        """
        cursor.executemany(query, customers)

        conn.commit()
        print(f"Added {cursor.rowcount} records to 'customers' table.")

        cursor.close()
        conn.close()

    except Exception as e:
        print(f"Error adding sample data: {e}")

if __name__ == "__main__":
    setup()
