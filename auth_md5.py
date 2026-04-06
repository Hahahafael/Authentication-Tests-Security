import sqlite3
import hashlib

def hash_md5(password):
    return hashlib.md5(password.encode()).hexdigest()

def registrar(username, password):
    senha_no_hash_md5 = hash_md5(password)
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor()
        try:
            cursor.execute("""INSERT INTO usuarios (username, password)VALUES (?, ?)""", (username, senha_no_hash_md5))
            connection.commit()
            print(f"Usuário {username} registrado com sucesso!")
        except sqlite3.IntegrityError:
            print("Usuário já existe.")

def login(username, password):
    senha_no_hash_md5 = hash_md5(password)
    with sqlite3.connect("users.db") as connection:
        cursor = connection.cursor()
        cursor.execute("""SELECT * FROM usuarios WHERE username=? AND password=? """, (username, senha_no_hash_md5))
        user = cursor.fetchone()
        return user is not None


