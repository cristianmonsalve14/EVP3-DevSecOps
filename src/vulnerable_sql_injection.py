import sqlite3


def get_user_info(username):
    """Versión vulnerable conservada únicamente como evidencia didáctica."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return result


if __name__ == "__main__":
    username = input("Enter username: ")
    print(get_user_info(username))
