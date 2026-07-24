import mysql.connector

def connect_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="jankc9656",
            database="hospital_db"
        )

        print("✅ Database Connected Successfully")

        return conn

    except Exception as e:
        print("❌ Connection Error:", e)

        return None


if __name__ == "__main__":
    connect_db()