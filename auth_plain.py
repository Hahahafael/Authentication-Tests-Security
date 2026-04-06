import sqlite3

def registrar(username, password):
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor() 
        try:
            cursor.execute("""
            INSERT INTO usuarios (username, password) VALUES (?, ?)""", (username, password))
            connection.commit()
            print(f"Usuário {username} registrado com sucesso!")
        except sqlite3.IntegrityError:
            print("Erro: Este nome de usuário já existe.")

def login(username, password):
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor()
        cursor.execute("""
        SELECT 1 FROM usuarios WHERE username=? AND password=?""", (username, password))
        user = cursor.fetchone()
        return user is not None


