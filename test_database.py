from adea.database.connection import get_connection

try:
    connection = get_connection()
    print("Successfully connected to ADEA PostgreSQL database!")

    with connection.cursor() as cursor:
        cursor.execute("SELECT version();")
        result = cursor.fetchone()

        print("\nPostgreSQL Version:")
        print(result[0])

    connection.close()

except Exception as error:
    print("Database connection failed!")
    print("Error:", error)