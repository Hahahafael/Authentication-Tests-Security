import sqlite3

def criar_banco_de_dados():
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,
            salt TEXT,
            tentativas_falhas INTEGER DEFAULT 0  -- Nova coluna!
        )""")


if __name__ == "__main__":
    criar_banco_de_dados()
    print("Banco criado com sucesso.")
