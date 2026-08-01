from app.db import get_connection


def test_connection():
    try:
        conn = get_connection()

        print("✅ Database connected successfully!")

        conn.close()

    except Exception as e:
        print("❌ Error")
        print(e)


if __name__ == "__main__":
    test_connection()